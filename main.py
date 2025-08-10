#! /usr/bin/python3

# Merger - A program that merges audio and video files into one using ffmpeg

import os, re
from pathlib import Path

# TODO: Create a new folder for the output files
# print('Files will be stored in a subfolder named "merger_output" from the current folder.')
# directory = Path.joinpath(Path.cwd(), './merger_output')
# if not Path.exists(directory):
#   new_folder = os.makedirs('./merger_output')

# TODO: Create a regular expression to find the audio and video file

regex_input = f'TypeScript Tutorial #{file_number} - '

regex = re.compile(regex_input)

# TODO: Walk the folder and use the regex to find the desired files

# TODO: Merge the files using ffmpeg and rename the output

# TODO: Move the output file into the newly created folder

# TODO: Folder deletion prompt