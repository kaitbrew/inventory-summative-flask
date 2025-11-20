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

def add_item(args):
    payload={'name':args.name,'quantity': args.quantity}
    resp=requests.port(api_url,json=payload)
    print(resp.json() if resp.ok else f"Error: {resp.text}")

def update_item(args):
    payload = {}
    if args.name:
        payload['name'] = args.name
    if args.quantity is not None:
        payload['quantity'] = args.quantity
    resp = requests.patch(f"{api_url}/{args.id}", json=payload)
    print(resp.json() if resp.ok else f"Error: {resp.text}")

def delete_item(args):
    resp = requests.delete(f"{api_url}/{args.id}")
    if resp.status_code == 204:
        print(f"Deleted item {args.id}")
    else:
        print(f"Error: {resp.text}")

def fetch_external(args):
    params = {}
    if args.barcode:
        params['barcode'] = args.barcode
    if args.name:
        params['name'] = args.name
    resp = requests.get(f"{API_URL}/fetch", params=params)
    print(resp.json() if resp.ok else f"Error: {resp.text}")