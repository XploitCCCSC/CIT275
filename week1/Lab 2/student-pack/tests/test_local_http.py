import http.client
import json
import threading

import pytest

from helpdesk_triage.local_http import create_server


@pytest.fixture
def server():
    instance=create_server(0)
    worker=threading.Thread(target=instance.serve_forever,daemon=True)
    worker.start()
    try:
        yield instance
    finally:
        instance.shutdown();instance.server_close();worker.join(timeout=3)


def request(server,body,path='/triage',headers=None,method='POST'):
    connection=http.client.HTTPConnection('127.0.0.1',server.server_port,timeout=4)
    try:
        connection.request(method,path,body=body,headers=headers or {'Content-Type':'application/json'})
        response=connection.getresponse()
        return response.status,json.loads(response.read())
    finally:
        connection.close()


@pytest.mark.parametrize('text,category',[
    ('wifi is unavailable','network'),('login is locked out','account'),
    ('keyboard is broken','hardware'),('install software','software'),('Where is the cafe?','other')])
def test_http_returns_category(server,text,category):
    status,result=request(server,json.dumps({'ticket_id':'fictional','text':text}))
    assert status==200 and result['category']==category


@pytest.mark.parametrize('body',[b'{broken',b'[]',b'{}',b'{"ticket_id":"f","text":null}',
                                b'{"ticket_id":"f","text":" "}',b'\xff'])
def test_http_rejects_malformed_ticket(server,body):
    assert request(server,body)[0]==400


def test_http_hides_demonstration_password(server):
    status,result=request(server,json.dumps({'ticket_id':'fictional','text':'wifi password=FICTIONAL_ONLY'}))
    assert status==200 and 'FICTIONAL_ONLY' not in json.dumps(result) and '[REDACTED]' in result['summary']


def test_http_is_loopback_only_and_health_is_explicit(server):
    assert server.server_address[0]=='127.0.0.1'
    assert request(server,None,path='/health',method='GET')[1]['environment']=='local HTTP mock'


def test_http_does_not_serve_project_files(server):
    assert request(server,None,path='/README.md',method='GET')[0]==404


def test_http_rejects_browser_origin(server):
    assert request(server,b'{}',headers={'Content-Type':'application/json','Origin':'https://example.invalid'})[0]==403


def test_http_rejects_other_content_type(server):
    assert request(server,b'{}',headers={'Content-Type':'text/plain'})[0]==415


def test_http_rejects_large_body(server):
    assert request(server,b'x'*4097)[0]==413


def test_http_rejects_unknown_post_route(server):
    assert request(server,b'{}',path='/other')[0]==404


def test_server_close_closes_its_listening_socket():
    instance=create_server(0)
    instance.server_close()
    assert instance.socket.fileno()==-1
