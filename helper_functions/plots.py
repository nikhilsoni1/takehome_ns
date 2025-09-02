import matplotlib.pyplot as plt

def color_violin_parts(parts, facecolor='#D43F3A', edgecolor='black', alpha=1):
    for pc in parts['bodies']:
        pc.set_facecolor(facecolor)
        pc.set_edgecolor(edgecolor)
        pc.set_alpha(alpha)
    try:
        parts["cquantiles"].set_color("black")
        parts["cquantiles"].set_linewidth(1)
        quantile_coords = list()
        for z in parts["cquantiles"].get_segments():
            quantile_coords.append(z[0])
        parts["cbars"].set_color("black")
        parts["cbars"].set_linewidth(1)

        parts["cmaxes"].set_color("black")
        parts["cmaxes"].set_linewidth(1)

        parts["cmins"].set_color("black")
        parts["cmins"].set_linewidth(1)
    except KeyError:
        quantile_coords = []
    return quantile_coords

def plot_flight_time_by_priority(df, facility_type, data_cutoff_quantile=0.95, show_quantiles=None, showmeans=False, showmedians=False, showextrema=False,facecolor='#D43F3A', edgecolor='black', alpha=1):
    df_filtered = df[df['facility_type'] == facility_type].copy()
    priorities = df_filtered['priority'].sort_values().unique()
    fig, axes = plt.subplots(1, len(priorities), figsize=(4 * len(priorities), 5))
    fig.suptitle(f"{facility_type} (Facility Type)", verticalalignment='baseline', fontsize=12)
    fig.tight_layout()
    if len(priorities) == 1:
        axes = [axes]
    for idx, priority in enumerate(priorities):
        df_priority = df_filtered[df_filtered['priority'] == priority].copy()
        flight_time = df_priority['flight_time_hrs'].dropna()
        filtered_time = flight_time[flight_time < flight_time.quantile(data_cutoff_quantile)]
        if filtered_time.empty:
            filtered_time = flight_time
        parts = axes[idx].violinplot([filtered_time.values], quantiles=show_quantiles, showmeans=showmeans, showmedians=showmedians, showextrema=showextrema)
        quantile_coords = color_violin_parts(parts, facecolor=facecolor, edgecolor=edgecolor, alpha=alpha)
        axes[idx].set_title(f"P{priority}")
        axes[idx].set_ylabel("Flight Time (hrs)")
        quantile_labels = [r"(p25)", r"(p50)", "(p75)"]
        for coord, quantile_label in zip(quantile_coords, quantile_labels):
            if coord[1] < 10:
                axes[idx].text(coord[0]*1.02, coord[1], f"{round(coord[1], 1)} {quantile_label}", color="#FFFFFF", fontsize=8)
            else:
                axes[idx].text(coord[0]*1.02, coord[1], f"{round(coord[1])} {quantile_label}", color="#FFFFFF", fontsize=8)

def plot_flight_time_by_facility(df, priority=0, data_cutoff_quantile=0.95, show_quantiles=None, showmeans=False, showmedians=False, showextrema=False,facecolor='#D43F3A', edgecolor='black', alpha=1):
    df_priority = df[df['priority'] == priority].copy()
    facility_types = df["facility_type"].sort_values().unique().tolist()
    if "n/a" in facility_types:
        facility_types.remove("n/a")
        facility_types.append("n/a")
    fig, axes = plt.subplots(1, len(facility_types), figsize=(4 * len(facility_types), 5))
    fig.suptitle(f"Priority - P{priority}", verticalalignment="baseline", fontsize=12)
    fig.tight_layout()
    if len(facility_types) == 1:
        axes = [axes]
    for idx, facility in enumerate(facility_types):
        df_facility = df_priority[df_priority['facility_type'] == facility].copy()
        if df_facility.empty:
            continue
        flight_time = df_facility['flight_time_hrs'].dropna()
        filtered_time = flight_time[flight_time < flight_time.quantile(data_cutoff_quantile)]
        if filtered_time.empty:
            filtered_time = flight_time
        parts = axes[idx].violinplot([filtered_time.values], quantiles=show_quantiles, showmeans=showmeans, showmedians=showmedians, showextrema=showextrema)
        quantile_coords = color_violin_parts(parts, facecolor=facecolor, edgecolor=edgecolor, alpha=alpha)
        axes[idx].set_title(f"{facility}")
        axes[idx].set_ylabel("Flight Time (hrs)")
        quantile_labels = [r"(p25)", r"(p50)", "(p75)"]
        for coord, quantile_label in zip(quantile_coords, quantile_labels):
            if coord[1] < 10:
                axes[idx].text(coord[0]*1.02, coord[1], f"{round(coord[1], 1)} {quantile_label}", color="#FFFFFF", fontsize=8)
            else:
                axes[idx].text(coord[0]*1.02, coord[1], f"{round(coord[1])} {quantile_label}", color="#FFFFFF", fontsize=8)
    # return fig, axes

def plot_flight_time_by_priority_all_facilities(df, data_cutoff_quantile=0.95, show_quantiles=None, showmeans=False, showmedians=False, showextrema=False,facecolor='#D43F3A', edgecolor='black', alpha=1):
    df_filtered = df.copy()
    priorities = df_filtered['priority'].sort_values().unique().tolist()
    priorities.pop(priorities.index(4))
    fig, axes = plt.subplots(1, len(priorities), figsize=(4 * len(priorities), 5))
    fig.suptitle(f"All Facilities", verticalalignment='baseline', fontsize=12)
    fig.tight_layout()
    if len(priorities) == 1:
        axes = [axes]
    for idx, priority in enumerate(priorities):
        df_priority = df_filtered[df_filtered['priority'] == priority].copy()
        flight_time = df_priority['flight_time_hrs'].dropna()
        filtered_time = flight_time[flight_time < flight_time.quantile(data_cutoff_quantile)]
        if filtered_time.empty:
            filtered_time = flight_time
        parts = axes[idx].violinplot([filtered_time.values], quantiles=show_quantiles, showmeans=showmeans, showmedians=showmedians, showextrema=showextrema)
        quantile_coords = color_violin_parts(parts, facecolor=facecolor, edgecolor=edgecolor, alpha=alpha)
        axes[idx].set_title(f"P{priority}")
        axes[idx].set_ylabel("Flight Time (hrs)")
        quantile_labels = [r"(p25)", r"(p50)", "(p75)"]
        for coord, quantile_label in zip(quantile_coords, quantile_labels):
            if coord[1] < 10:
                axes[idx].text(coord[0]*1.02, coord[1], f"{round(coord[1], 1)} {quantile_label}", color="#FFFFFF", fontsize=8)
            else:
                axes[idx].text(coord[0]*1.02, coord[1], f"{round(coord[1])} {quantile_label}", color="#FFFFFF", fontsize=8)