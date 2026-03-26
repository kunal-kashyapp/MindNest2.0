from fastapi import FastAPI
from .routes import bookings, chatbot_route, wellness, forum, admin
from .utils import init_db

app = FastAPI(title='Student Mental Health Backend')

init_db()

app.include_router(bookings.router)
app.include_router(chatbot_route.router)
app.include_router(wellness.router)
app.include_router(forum.router)
app.include_router(admin.router)

@app.get('/')
async def root():
    return { 'service': 'student-mental-health-backend', 'status': 'healthy' }
