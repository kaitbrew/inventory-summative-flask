import argparse
import requests
import sys

api_url="http://localhost:5000/inventory"

def list_items(args):
    resp=requests.get(api_url)
    print(resp.json())

def view_item(args):
    resp=requests.get(f"{api_url}/{args.id}")
    if resp.status_code==200:
        print(resp.json())
    else:
        print(f"Error:{resp.text}",file=sys.stderr)