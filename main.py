#! /usr/bin/python3

# Merger - A program that merges audio and video files into one using ffmpeg

import os, re, sys
from pathlib import Path

# TODO: Create a new folder for the output files
# print('Files will be stored in a subfolder named "merger_output" from the current folder.')
# directory = Path.joinpath(Path.cwd(), './merger_output')
# if not Path.exists(directory):
#   new_folder = os.makedirs('./merger_output')

# TODO: Create a regular expression to find the audio and video file

# TODO: Walk the folder and use the regex to find the desired files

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
    print(file_name)
    files_to_merge.append(file_name)

  # Only merge two files at a time
  if len(files_to_merge) >= 2:
    regex_file_number += 1
    print('buffer full')
    break


# print(f'Merging {files_to_merge[0]} and {files_to_merge[1]}')

# TODO: Merge the files using ffmpeg and rename the output

# TODO: Move the output file into the newly created folder

# TODO: Folder deletion prompt