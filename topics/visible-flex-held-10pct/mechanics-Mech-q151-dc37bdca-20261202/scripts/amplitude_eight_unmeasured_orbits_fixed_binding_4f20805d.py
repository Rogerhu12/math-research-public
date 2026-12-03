"""Run the original eight-field half-angle selection with a private, correctly bound namespace."""
import amplitude_previously_unread_path_angles_4f20805d as previous


def main():
    original = previous.original
    resume = previous.bound(original.restore, __file__=__file__)
    run = previous.bound(original.run, __file__=__file__, restore=resume)
    # 'original' names both the original field loader in run's globals and the first argument of bound().
    # Only the freshly copied globals are updated. The original full-inventory loader stays available.
    run.__globals__['original'] = previous.signed_selection
    previous.bound(original.main, __file__=__file__, run=run)()


if __name__ == '__main__':
    main()
