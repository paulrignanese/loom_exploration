base_dir_path = '/home/paul/Desktop/neuropixel/1225'
loom_stim_sampling_rate = 30303.0
num_channels_loom = 14

#QM filtering thresholds
min_firing_rate: float = 0.1  # those are standard parameters for good unit selection
max_isi_violation_ratio: float = 0.5
min_presence_ratio: float = 0.9
min_snr: float = 5.0
max_amplitude_median: float = 300.0