from fastapi import FastAPI
app=FastAPI(title='aimetaverse-demo')
@app.get('/api/health')
def h(): return {'status':'ok','node':'aimetaverse-demo'}
