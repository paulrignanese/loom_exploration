import spikeinterface as si
import os

base_dir_path = '/home/paul/Desktop/neuropixel/1225'

files_list = os.listdir(base_dir_path)

analyzer_file = [i for i in files_list if i.endswith('zarr')][0]
loom_stim_file = [i for i in files_list if i.endswith('.obx.bin')][0]

analyzer_file_path = os.path.join(base_dir_path, analyzer_file)
loom_stim_file_path = os.path.join(base_dir_path, loom_stim_file)

print()