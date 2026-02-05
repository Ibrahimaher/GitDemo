
from django.http import JsonResponse
from moviepy.editor import VideoFileClip

def video_to_audio():
    video_path = 'G:/Are_U_GoodAnalyze.This.mp4'  # Update with the path to your video file
    audio_path = 'G:/aadeos.mp3'  # Update with the path to save the audio file

    try:
        video = VideoFileClip(video_path)
        audio = video.audio
        audio.write_audiofile(audio_path)

        return audio
    except Exception as e:
        return JsonResponse({'errorrr': str(e)})
