#! /usr/bin/python3

# Merger - A program that merges audio and video files into one using ffmpeg

import os, re, sys, subprocess, shutil, send2trash
from pathlib import Path

# Create a new folder for the output files
print('Files will be stored in a subfolder named "merger_output" from the current folder.')
directory_output = Path.joinpath(Path.cwd(), './merger_output')
if not Path.exists(directory_output):
  new_folder = os.makedirs('./merger_output')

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
  return destination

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
    merged_output = handle_output(video_file, output_name)
    print(f'Files merged check: {merged_output}')

    files_to_merge.clear()

# TODO: Folder deletion prompt
def delete_folder(folder_name):
  send2trash.send2trash(folder_name)

print("All files meged successfully. Would you like to send the unmerged files' folder to the trash ?")
delete_prompt = input("Press y to continue and n or any other key to exit: ")
if delete_prompt == 'y' or delete_prompt == 'Y':
  delete_folder(target_folder)

print('Thank you for using merger.')