import cv2
import numpy as np
import time

print("Starting video generation...")
start_time = time.time()

# 1. Setup the video file (1080p, 30 frames per second, 5 seconds long)
width, height = 1920, 1080
fps = 30
seconds = 5
fourcc = cv2.VideoWriter_fourcc(*'mp4v') # This tells it to make an .mp4 file
video = cv2.VideoWriter('test_video.mp4', fourcc, fps, (width, height))

# 2. Create the frames (30 frames * 5 seconds = 150 frames total)
for frame_count in range(fps * seconds):
    # Make a plain white background
    frame = np.ones((height, width, 3), dtype=np.uint8) * 255
    
    # Write some basic text on the screen
    cv2.putText(frame, 'StudyVid AI - Whiteboard Test', (300, 500), 
                cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 0), 5, cv2.LINE_AA)
    
    # Add this frame to the video
    video.write(frame)

# 3. Finish up and save
video.release()
end_time = time.time()

print(f"Done! Created a {seconds}-second video in {end_time - start_time:.2f} seconds.")