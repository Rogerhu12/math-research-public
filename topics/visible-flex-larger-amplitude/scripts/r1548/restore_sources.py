"""Restore exact R1548 source or its original frozen artifact; run no science."""
import argparse,base64,hashlib,json,os,pathlib,subprocess
SOURCE=[("76baf0fe637e44aead53d5129f3b3be7725a1ebf",7922),("2a57c6c369844303e4523aca43a27f111c8ce769",16818),("b89547e846ffdc2d9bc25e35f75f23a3df6a3b17",8499),("1507fe6fd32c4eb6dd873a186e5c3472c692a66e",7938),("bce9b2179296f4f6c7f5c4677cc29d4295079095",3997),("9991aabfa5b32775a81852a1f70e4e544c66b1d2",8501),("1ad354bf768a54d24cde77d50d8ced1cbfde061d",6916),("d1be10381dfed898ad8a538e76741e8330bbf9ff",6498),("5bb50c6551cce40ff8d4b75da8011db340c5c40d",5163)]
REPO="Rogerhu12/math-research-public"
def blob(sha,size):
    r=json.loads(subprocess.check_output(["gh","api","repos/"+REPO+"/git/blobs/"+sha]))
    b=base64.b64decode(r["content"])
    assert r["size"]==size==len(b)<100000
    assert hashlib.sha1(b"blob "+str(size).encode()+b"\0"+b).hexdigest()==sha
    return b
def main():
    p=argparse.ArgumentParser();p.add_argument("output",type=pathlib.Path)
    p.add_argument("--original-artifact",action="store_true");args=p.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    if args.original_artifact:
        b=subprocess.check_output(["gh","api","repos/"+REPO+"/actions/artifacts/16362331491/zip"])
        assert hashlib.sha256(b).hexdigest()=="65e82bee520d8fbb3ac5c585f86810b8ce8782d57d818d21af0fa2d87032eab2"
        (args.output/"original-word0.zip").write_bytes(b)
        print("Restored the exact original frozen artifact; no optimizer executed.")
        return
    for sha,size in SOURCE:
        data=json.loads(blob(sha,size))
        for name,text in data["files"].items():
            assert pathlib.Path(name).name==name and name.endswith(".py")
            (args.output/name).write_text(text)
    raw=blob("aa97d972a378418c8d50db24ff55e46d8a0bc0db",13925)
    (args.output/"directed_frozen_shoulder.py").write_bytes(raw)
    print("Restored original producer sources and the original verifier; no scientific computation executed.")
if __name__=="__main__":main()
