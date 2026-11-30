from fastapi.testclient import TestClient
from app.main import app
import httpx
from unittest.mock import patch, AsyncMock

client = TestClient(app)

def test_health():
    assert client.get('/health').json()['version'] == '1.0.0-rc.1'

def test_validation():
    assert client.post('/api/v1/chat', json={'message':''}).status_code == 422

def test_chat():
    with patch('app.main.httpx.AsyncClient') as mock:
        upstream = mock.return_value.__aenter__.return_value
        upstream.post = AsyncMock(return_value=httpx.Response(200,json={'message':{'content':'Hola'}},request=httpx.Request('POST','http://localhost')))
        response=client.post('/api/v1/chat',json={'message':'Hola','model':'test','history':[{'role':'user','content':'Antes'}]})
        assert response.json()=={'reply':'Hola'}
        assert upstream.post.call_args.kwargs['json']['messages'][1]['content']=='Antes'

def test_models():
    with patch('app.main.httpx.AsyncClient') as mock:
        mock.return_value.__aenter__.return_value.get=AsyncMock(return_value=httpx.Response(200,json={'models':[{'name':'test'}]},request=httpx.Request('GET','http://localhost')))
        assert client.get('/api/v1/models').json()=={'models':['test']}

def test_unavailable():
    with patch('app.main.httpx.AsyncClient') as mock:
        mock.return_value.__aenter__.return_value.post=AsyncMock(side_effect=httpx.ConnectError('offline'))
        assert client.post('/api/v1/chat',json={'message':'Hola'}).status_code==502


def test_blank():
    assert client.post("/api/v1/chat", json={"message":"   "}).status_code == 422
