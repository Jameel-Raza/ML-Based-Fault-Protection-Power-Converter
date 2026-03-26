label_data = out.label_data;

labels_numeric = cell2mat(label_data.Data);
time_vector = seconds(label_data.Time);
label_ts = timeseries(labels_numeric, time_vector);