
from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Video data
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TRAINING_VIDEOS = {
    "gate": [
        {
            "id": "gate_v1",
            "role": "gate",
            "scene": 1,
            "feature": "Full Gate Training",
            "feature_icon": "🎓",
            "title_ar": "تدريب موظفي البوابة — الدليل الكامل",
            "title_en": "Gate Staff Full Training Guide",
            "description_ar": (
                "الفيديو الشامل لكل إجراءات موظف البوابة: "
                "تسجيل الحضور بالـ GPS • مسح التذاكر • الاسترجاع • "
                "Dashboard • Zubot • Lost & Found"
            ),
            "description_en": (
                "Complete guide covering all gate staff procedures: "
                "GPS check-in • ticket scanning • refunds • dashboard • ZooBot • emergencies"
            ),
            "duration_seconds": 300,
            "thumbnail_url": "https://drive.google.com/thumbnail?id=11Y5dYUsIkiywQBoHyBjzypcvmQp8CkFy",
            "video_url": "https://drive.google.com/file/d/11Y5dYUsIkiywQBoHyBjzypcvmQp8CkFy/preview",
            "is_required": True
        }
    ],

    # ✅ NEW KEEPER VIDEO
    "keeper": [
        {
            "id": "keeper_v1",
            "role": "keeper",
            "scene": 1,
            "feature": "Full Keeper Training",
            "feature_icon": "🦁",
            "title_ar": "تدريب الحارس — الدليل الكامل",
            "title_en": "Keeper Full Training Guide",
            "description_ar": (
                "دليل شامل للحارس: اختيار الحيوانات • نظام الإطعام • "
                "الإبلاغ عن الطوارئ • تسجيل الملاحظات • Dashboard • العمل الجماعي"
            ),
            "description_en": (
                "Complete keeper training: animal assignment • feeding system • "
                "emergency reporting • observations • dashboard • teamwork"
            ),
            "duration_seconds": 330,
            "thumbnail_url": "https://drive.google.com/thumbnail?id=1eF9J-TFXlGibnuDvCHNxiyoTRHgucWpv",
            "video_url": "https://drive.google.com/file/d/1eF9J-TFXlGibnuDvCHNxiyoTRHgucWpv/preview",
            "is_required": True
        }
    ]
}

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Models
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
class VideoItem(BaseModel):
    id: str
    role: str
    scene: int
    feature: str
    feature_icon: str
    title_ar: str
    title_en: str
    description_ar: str
    description_en: str
    duration_seconds: int
    thumbnail_url: str
    video_url: str
    is_required: bool


class VideosResponse(BaseModel):
    role: str
    total: int
    videos: List[VideoItem]


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# Endpoints
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

@router.get("/videos/{role}", response_model=VideosResponse)
def get_videos_by_role(role: str):
    videos = TRAINING_VIDEOS.get(role, [])
    return VideosResponse(
        role=role,
        total=len(videos),
        videos=videos
    )
