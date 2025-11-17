import pandas
import spikeinterface as si
import spikeinterface.extractors as se
import spikeinterface.widgets as sw
import os
import matplotlib.pyplot as plt
import matplotlib
import pandas as pd
import numpy as np
matplotlib.use('TkAgg')

base_dir_path = '/home/paul/Desktop/neuropixel/1225'

#QM filtering thresholds
min_firing_rate: float = 0.1  # those are standard parameters for good unit selection
max_isi_violation_ratio: float = 0.5
min_presence_ratio: float = 0.9
min_snr: float = 5.0
max_amplitude_median: float = 300.0

files_list = os.listdir(base_dir_path)

analyzer_file = [i for i in files_list if i.endswith('zarr')][0]
loom_stim_file = [i for i in files_list if i.endswith('.obx.bin')][0]
quality_metrics_file = [i for i in files_list if i.endswith('.csv')][0]

analyzer_file_path = os.path.join(base_dir_path, analyzer_file)
loom_stim_file_path = os.path.join(base_dir_path, loom_stim_file)
quality_metrics_file_path = os.path.join(base_dir_path, quality_metrics_file)

analyzer = si.load_sorting_analyzer(analyzer_file_path)
loom_stim = se.read_binary(loom_stim_file_path, num_channels=14, sampling_frequency=30303.0, dtype='int16')
quality_metrics = pandas.read_csv(quality_metrics_file_path)
loom_stim_trace = loom_stim.get_traces()[:, 0]
filtered_quality_metrics = quality_metrics.loc[(quality_metrics['firing_rate']>min_firing_rate)
                                               &(quality_metrics['isi_violations_ratio']<max_isi_violation_ratio)
                                               &(quality_metrics['presence_ratio']>min_presence_ratio)
                                               &(quality_metrics['snr']>min_snr)]

good_units_ids = filtered_quality_metrics['Unnamed: 0'].values

fig, ax = plt.subplots(1, 1) #TODO extract this into own plotting function
sw.plot_rasters(analyzer, unit_ids=good_units_ids, ax=ax)
ax.plot(np.arange(0, len(loom_stim_trace))/30303.0, loom_stim_trace/700)
plt.show()
print()