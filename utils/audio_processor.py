import yt_dlp
import os
from pydub import AudioSegment

DOWNLOAD_DIR='downloads'

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_youtube_audio(url)->str:
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'wav',
            'preferredquality': '192',
        }],
        "quiet": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info_dict = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info_dict).replace(".webm", ".wav").replace(".m4a", ".wav")
    return filename
        
        

def convert_audio_to_wav(input_file_path: str) -> str:
    output_file_path=os.path.splitext(input_file_path)[0] + '_converted.wav'
    audio = AudioSegment.from_file(input_file_path)
    audio=audio.set_frame_rate(16000).set_channels(1)
    audio.export(output_file_path, format='wav') 
    return output_file_path




def chunk_audio(input_file_path: str, chunk_minutes: int =10) -> list:
    audio = AudioSegment.from_file(input_file_path)
    chunk_length_ms = chunk_minutes * 60 * 1000
    chunks = []
    for i in range(0, len(audio), chunk_length_ms):
        chunk = audio[i:i + chunk_length_ms]
        chunk_file_path = os.path.splitext(input_file_path)[0] + f'_chunk_{i // chunk_length_ms}.wav'
        chunk.export(chunk_file_path, format='wav')
        chunks.append(chunk_file_path)
    return chunks

def process_audio(source:str)->list:
    if source.startswith("http://") or source.startswith("https://"):
        audio_file_path = download_youtube_audio(source)
    else:
        audio_file_path = source

    converted_audio_path = convert_audio_to_wav(audio_file_path)
    audio_chunks = chunk_audio(converted_audio_path)
    return audio_chunks
