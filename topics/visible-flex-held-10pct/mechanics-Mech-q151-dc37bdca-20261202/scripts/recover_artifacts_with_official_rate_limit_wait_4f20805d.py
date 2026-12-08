"""Wait on documented GitHub API rate-limit responses during exact input recovery.

The original downloader, credentials, redirects, caches, and SHA checks remain
unchanged. This adapter applies only to GET/HEAD requests to api.github.com.
Both recovery subprocesses share one 60-minute rate-wait deadline.
"""
from datetime import timezone
from email.utils import parsedate_to_datetime
from hashlib import sha256
import json
import math
from pathlib import Path
import runpy
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ORIGINAL_SHA256 = 'e00dc492192dabf4816ccf776523b4083595dd2ea5a4be23c0a6b98368eaf51a'
WAIT_BUDGET_SECONDS = 3600.
RESET_BUFFER_SECONDS = 2


class RateLimitWaitBudgetExceeded(RuntimeError):
    pass


def number(value):
    try:
        n = float(value)
    except (ValueError, TypeError, OverflowError):
        return None
    return n if math.isfinite(n) and n >= 0 else None


def date(value):
    try:
        d = parsedate_to_datetime(value)
        if d.tzinfo is None:
            d = d.replace(tzinfo=timezone.utc)
        n = d.timestamp()
        return n if math.isfinite(n) else None
    except (ValueError, TypeError, OverflowError, AttributeError):
        return None


def policy(code, headers, now, attempt):
    """Return a conservative delay from actual headers, or None."""
    if code not in (403, 429):
        return None
    remaining_zero = str(headers.get('X-RateLimit-Remaining', '')).strip() == '0'
    stamp = date(headers.get('Date'))
    reference = now if stamp is None else stamp
    raw_retry = headers.get('Retry-After')
    retry = number(raw_retry)
    if retry is None and raw_retry is not None:
        deadline = date(raw_retry)
        if deadline is not None:
            retry = max(0., deadline - reference)
    if code == 403 and not remaining_zero and retry is None:
        return None
    reset = number(headers.get('X-RateLimit-Reset')) if remaining_zero else None
    delays = []
    if retry is not None:
        delays.append(retry)
    if reset is not None:
        delays.append(max(0., reset - reference))
    # Retry-After is a minimum; a later known primary reset also has to pass.
    delay = math.ceil(max(delays)) + RESET_BUFFER_SECONDS if delays else 0
    if delay <= RESET_BUFFER_SECONDS:
        delay = min(60 * 2 ** min(attempt, 4), 900)
    return dict(status=code, wait_seconds=delay, remaining_zero=remaining_zero,
                retry_after_seconds=retry, reset_epoch=reset,
                clock_source='response Date' if stamp is not None else 'local UTC')


def api(url):
    try:
        u = urllib.parse.urlsplit(url)
        return (u.scheme == 'https' and u.hostname == 'api.github.com'
                and u.port in (None, 443) and u.username is None and u.password is None)
    except (ValueError, TypeError):
        return False


def eligible(fullurl, data, error):
    if isinstance(fullurl, urllib.request.Request):
        method, url = fullurl.get_method(), fullurl.full_url
    else:
        method, url = ('GET' if data is None else 'POST'), fullurl
    return method in ('GET', 'HEAD') and api(url) and api(error.geturl())


class RateWait:
    def __init__(self, original, deadline):
        self.original = original
        # One parent deadline covers both original-field and cap subprocesses.
        self.deadline = time.monotonic() + min(WAIT_BUDGET_SECONDS, max(0., deadline - time.time()))
        self.waited = 0.

    def wait(self, info):
        delay = info['wait_seconds']
        remaining = self.deadline - time.monotonic()
        if delay > remaining:
            print(json.dumps(dict(event='github_rate_wait_budget_exhausted', **info,
                                  waited_seconds=self.waited,
                                  remaining_budget_seconds=max(0., remaining))), flush=True)
            raise RateLimitWaitBudgetExceeded(
                'The documented API wait exceeds the remaining recovery wait budget; no early request was sent')
        print(json.dumps(dict(event='github_rate_limit_wait', **info,
                              waited_seconds=self.waited,
                              wait_budget_seconds=WAIT_BUDGET_SECONDS)), flush=True)
        deadline = time.monotonic() + delay
        while True:
            left = deadline - time.monotonic()
            if left <= 0:
                break
            before = time.monotonic()
            time.sleep(min(60., left))
            self.waited += time.monotonic() - before
        if time.monotonic() > self.deadline:
            raise RateLimitWaitBudgetExceeded(
                'Actual recovery waiting consumed the full budget; no further request was sent')

    def open(self, opener, fullurl, *args, **kwargs):
        attempt = 0
        while True:
            try:
                return self.original(opener, fullurl, *args, **kwargs)
            except urllib.error.HTTPError as error:
                data = kwargs.get('data', args[0] if args else None)
                if not eligible(fullurl, data, error):
                    raise
                info = policy(error.code, error.headers or {}, time.time(), attempt)
                if info is None:
                    if error.code == 403:
                        h = error.headers or {}
                        print(json.dumps(dict(event='github_403_without_rate_limit_evidence',
                            status=error.code, remaining=number(h.get('X-RateLimit-Remaining')),
                            limit=number(h.get('X-RateLimit-Limit')), reset_epoch=number(h.get('X-RateLimit-Reset')),
                            retry_after_present=h.get('Retry-After') is not None,
                            response_date_epoch=date(h.get('Date')))), flush=True)
                    raise
                error.close()
                self.wait(info)
                attempt += 1


def self_test():
    # Pure policy cases; no network, credentials, shell model, or archive access.
    assert policy(403, {}, 1000., 0) is None
    assert policy(403, {'X-RateLimit-Remaining': '8'}, 1000., 0) is None
    assert policy(500, {'Retry-After': '60'}, 1000., 0) is None
    assert policy(429, {}, 1000., 0)['wait_seconds'] == 60
    assert policy(429, {}, 1000., 1)['wait_seconds'] == 120
    assert policy(429, {'Retry-After': '60.5'}, 1000., 0)['wait_seconds'] == 63
    h = {'Date': 'Thu, 01 Jan 1970 00:16:40 GMT',
         'X-RateLimit-Remaining': '0', 'X-RateLimit-Reset': '1120'}
    assert policy(403, h, 999999., 0)['wait_seconds'] == 122
    assert policy(403, dict(h, **{'Retry-After': '150'}), 1000., 0)['wait_seconds'] == 152
    assert policy(403, dict(h, **{'Retry-After': '30'}), 1000., 0)['wait_seconds'] == 122
    assert policy(429, {'Date': h['Date'], 'Retry-After': 'Thu, 01 Jan 1970 00:18:40 GMT'},
                  999999., 0)['wait_seconds'] == 122
    assert policy(302, {'Retry-After': '60'}, 1000., 0) is None
    assert api('https://api.github.com/repos/a/b')
    assert not api('https://api.github.com.example/repos/a/b')
    assert not api('https://storage.example/signed')
    print(json.dumps(dict(event='verified_recovery_rate_wait_policy', network_requests=0)), flush=True)


def main():
    self_test()
    if sys.argv[1:] == ['--self-test']:
        return
    source = Path(__file__).resolve().parents[2] / 'scripts/resume_a1252693/recover_artifacts.py'
    if sha256(source.read_bytes()).hexdigest() != ORIGINAL_SHA256:
        raise RuntimeError('The original artifact recovery source changed')
    if sys.argv[1:2] == ['--rate-wait-deadline']:
        if len(sys.argv) < 3 or number(sys.argv[2]) is None:
            raise ValueError('Invalid shared recovery rate-wait deadline')
        deadline = float(sys.argv[2])
        arguments = sys.argv[3:]
    else:
        deadline = time.time() + WAIT_BUDGET_SECONDS
        arguments = sys.argv[1:]
    original = urllib.request.OpenerDirector.open
    waiter = RateWait(original, deadline)
    def limited_open(opener, fullurl, *args, **kwargs):
        return waiter.open(opener, fullurl, *args, **kwargs)
    argv = sys.argv[:]
    try:
        urllib.request.OpenerDirector.open = limited_open
        sys.argv[:] = [str(source), *arguments]
        runpy.run_path(str(source), run_name='__main__')
    finally:
        urllib.request.OpenerDirector.open = original
        sys.argv[:] = argv


if __name__ == '__main__':
    main()
