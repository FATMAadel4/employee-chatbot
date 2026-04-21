 from fastapi import FastAPI
 from fastapi.middleware.cors import CORSMiddleware
 from dotenv import load_dotenv
 from routers.chat import router as chat_router
 from routers.videos import router as videos_router
 from routers.suggestions import router as suggestions_router

 load_dotenv()

 app = FastAPI(
     title="Employee Chatbot API",
     description="AI Training Chatbot + Videos + Suggestions for ZooVerse Employee App",
     version="1.0.0"
 )

 app.add_middleware(
     CORSMiddleware,
     allow_origins=["*"],
     allow_methods=["*"],
     allow_headers=["*"],
 )

 app.include_router(chat_router,        prefix="/api", tags=["Chatbot"])
 app.include_router(videos_router,      prefix="/api/training", tags=["Training Videos"])
 app.include_router(suggestions_router, prefix="/api", tags=["Suggestions"])

 @app.get("/")
 def root():
     return {
         "status": "Employee Chatbot API is running ✅",
         "endpoints": {
             "chat":        "POST /api/chat",
             "suggestions": "GET  /api/suggestions/{role}?lang=ar",
             "videos":      "GET  /api/training/videos/{role}",
             "docs":        "GET  /docs"
         }
     }