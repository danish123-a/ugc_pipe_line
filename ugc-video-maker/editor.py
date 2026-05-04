from moviepy.editor import VideoFileClip, AudioFileClip

def merge_assets(video_path, audio_path, output_path="output/FINAL_UGC_AD.mp4"):
    print("🎬 Step 4: Stitching audio and video together...")
    
    # Load the files
    video = VideoFileClip(video_path)
    audio = AudioFileClip(audio_path)
    
    # Attach audio to video. (If video is shorter than audio, we cut the audio to match)
    final_video = video.set_audio(audio)
    final_video = final_video.set_duration(video.duration) 
    
    # Export
    final_video.write_videofile(output_path, codec="libx264", audio_codec="aac", logger=None)
    
    # Free memory
    video.close()
    audio.close()
    print(f"   🎉 SUCCESS! Final UGC Video saved to {output_path}")