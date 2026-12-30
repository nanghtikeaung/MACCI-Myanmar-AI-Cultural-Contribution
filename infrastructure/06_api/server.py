#!/usr/bin/env python3
"""Stdlib static API server. Creator: Nang Htike Aung."""
import http.server,pathlib
class H(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*a,**k): super().__init__(*a,directory=str(pathlib.Path(__file__).parent),**k)
if __name__=="__main__": http.server.HTTPServer(("127.0.0.1",8000),H).serve_forever()
