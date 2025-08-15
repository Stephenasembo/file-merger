#! /usr/bin/python3

# Merger - A program that merges audio and video files into one using ffmpeg

import os, re, sys, subprocess, shutil
from pathlib import Path

# TODO: Create a new folder for the output files
print('Files will be stored in a subfolder named "merger_output" from the current folder.')
directory_output = Path.joinpath(Path.cwd(), './merger_output')
if not Path.exists(directory_output):
  new_folder = os.makedirs('./merger_output')

# TODO: Create a regular expression to find the audio and video file

# TODO: Walk the folder and use the regex to find the desired files

def find_video(file_name):
  regex = re.compile(r"\.mp4$")
  match = regex.search(file_name)
  if match == None:
    return None
  else:
    return file_name
  
def handle_output(video_name, output_name):
  output = Path.joinpath(target_folder, output_name)
  destination = Path.joinpath(directory_output, video_name)
  shutil.move(output, destination)

target_folder = Path.joinpath(Path.cwd(), './target_folder')
files_found = os.listdir(target_folder)
number_of_files = len(files_found)
if number_of_files == 0:
  print('No files found to merge.\nProgram exiting...')
  sys.exit()

print(f'{number_of_files} files found.')

files_to_merge = []
regex_file_number = 1

for file_name in files_found:
  regex_input = f'TypeScript Tutorial #{regex_file_number} - '
  regex = re.compile(regex_input)
  match = regex.search(file_name)
  if not match == None:
    files_to_merge.append(file_name)

  # Only merge two files at a time
  if len(files_to_merge) >= 2:
    regex_file_number += 1
    is_video = find_video(files_to_merge[0])
    if not is_video:
      audio_file = files_to_merge[0]
      video_file = files_to_merge[1]
    else:
      video_file = files_to_merge[0]
      audio_file = files_to_merge[1]
    
    output_name = 'merged_output.mp4'
    print(f'Merging "{video_file}" and "{audio_file}"')
    subprocess.run(['ffmpeg', '-i', video_file, '-i', audio_file, '-c:v', 'copy', '-map', '1:a', output_name])
    handle_output(video_file, output_name)

    break

# TODO: Merge the files using ffmpeg and rename the output

# merge_command = f'ffmpeg -i {video_file} -i ${audio_file} -c:v copy -map 0:v -map 1:a ${output_name}'

# TODO: Move the output file into the newly created folder

# TODO: Folder deletion prompt