import numpy as np
from matplotlib import pyplot as plt
from spikeinterface import widgets as sw


def plot_raster_with_loom_trace(analyzer, good_units_ids, loom_stim_trace, loom_stim_sampling_rate, loom_trace_scaling_factor):
    fig, ax = plt.subplots(1, 1)
    sw.plot_rasters(analyzer, unit_ids=good_units_ids, ax=ax)
    ax.plot(np.arange(0, len(loom_stim_trace)) / loom_stim_sampling_rate, loom_stim_trace / loom_trace_scaling_factor)
    ax.spines['top'].set_visible(True)
    ax.spines['right'].set_visible(True)
    plt.show()
