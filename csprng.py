#!/usr/bin/env python3
"""csprng - Secure random generation."""
import sys,argparse,json,secrets,string
def main():
    p=argparse.ArgumentParser(description="CSPRNG")
    sub=p.add_subparsers(dest="cmd")
    i=sub.add_parser("int");i.add_argument("--min",type=int,default=0);i.add_argument("--max",type=int,default=100);i.add_argument("-n",type=int,default=1)
    b=sub.add_parser("bytes");b.add_argument("count",type=int,default=32,nargs="?")
    t=sub.add_parser("token");t.add_argument("--length",type=int,default=32);t.add_argument("--type",choices=["hex","url","alpha"],default="hex")
    args=p.parse_args()
    if args.cmd=="int":
        nums=[secrets.randbelow(args.max-args.min+1)+args.min for _ in range(args.n)]
        print(json.dumps({"numbers":nums}))
    elif args.cmd=="bytes":
        b=secrets.token_bytes(args.count)
        print(json.dumps({"hex":b.hex(),"base64":__import__("base64").b64encode(b).decode(),"length":args.count}))
    elif args.cmd=="token":
        if args.type=="hex":t=secrets.token_hex(args.length//2)
        elif args.type=="url":t=secrets.token_urlsafe(args.length)
        else:t="".join(secrets.choice(string.ascii_letters+string.digits) for _ in range(args.length))
        print(json.dumps({"token":t,"type":args.type,"length":len(t)}))
    else:p.print_help()
if __name__=="__main__":main()
