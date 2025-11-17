import spikeinterface as si
import spikeinterface.extractors as se
import os
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('TkAgg')

base_dir_path = '/home/paul/Desktop/neuropixel/1225'

files_list = os.listdir(base_dir_path)

analyzer_file = [i for i in files_list if i.endswith('zarr')][0]
loom_stim_file = [i for i in files_list if i.endswith('.obx.bin')][0]

analyzer_file_path = os.path.join(base_dir_path, analyzer_file)
loom_stim_file_path = os.path.join(base_dir_path, loom_stim_file)

analyzer = si.load_sorting_analyzer(analyzer_file_path)
loom_stim = se.read_binary(loom_stim_file_path, num_channels=14, sampling_frequency=30303.0, dtype='int16')

loom_stim_trace = loom_stim.get_traces()[:, 0]
print()