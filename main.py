import pandas
import spikeinterface as si
import spikeinterface.extractors as se
import spikeinterface.widgets as sw
import os
import matplotlib.pyplot as plt
import matplotlib
import pandas as pd
import numpy as np

from params import base_dir_path, num_channels_loom, loom_stim_sampling_rate, min_firing_rate, max_isi_violation_ratio, \
    min_presence_ratio, min_snr

matplotlib.use('TkAgg')

files_list = os.listdir(base_dir_path)

analyzer_file = [i for i in files_list if i.endswith('zarr')][0]
loom_stim_file = [i for i in files_list if i.endswith('.obx.bin')][0]
quality_metrics_file = [i for i in files_list if i.endswith('.csv')][0]

analyzer_file_path = os.path.join(base_dir_path, analyzer_file)
loom_stim_file_path = os.path.join(base_dir_path, loom_stim_file)
quality_metrics_file_path = os.path.join(base_dir_path, quality_metrics_file)

analyzer = si.load_sorting_analyzer(analyzer_file_path)
loom_stim = se.read_binary(loom_stim_file_path, num_channels=num_channels_loom, sampling_frequency=loom_stim_sampling_rate, dtype='int16')
quality_metrics = pandas.read_csv(quality_metrics_file_path)
loom_stim_trace = loom_stim.get_traces()[:, 0]
filtered_quality_metrics = quality_metrics.loc[(quality_metrics['firing_rate']>min_firing_rate)
                                               &(quality_metrics['isi_violations_ratio']<max_isi_violation_ratio)
                                               &(quality_metrics['presence_ratio']>min_presence_ratio)
                                               &(quality_metrics['snr']>min_snr)]

good_units_ids = filtered_quality_metrics['Unnamed: 0'].values


def plot_raster_with_loom_trace(analyzer, good_units_ids, loom_stim_trace, loom_stim_sampling_rate, loom_trace_scaling_factor):
    fig, ax = plt.subplots(1, 1)
    sw.plot_rasters(analyzer, unit_ids=good_units_ids, ax=ax)
    ax.plot(np.arange(0, len(loom_stim_trace)) / loom_stim_sampling_rate, loom_stim_trace / loom_trace_scaling_factor)
    ax.spines['top'].set_visible(True)
    ax.spines['right'].set_visible(True)
    
    plt.show()

loom_trace_scaling_factor = 700

plot_raster_with_loom_trace(analyzer, good_units_ids, loom_stim_trace, loom_stim_sampling_rate, loom_trace_scaling_factor)