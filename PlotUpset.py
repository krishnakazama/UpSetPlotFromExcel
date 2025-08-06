import pandas as pd
from matplotlib import pyplot as plt
from upsetplot import from_contents, UpSet
import os
import argparse

def generate_upset_plot(excel_path, output_dir):
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Load Excel file
    df = pd.read_excel(excel_path)
    df = df.dropna(how='all')  # remove empty rows
    print(f"Columns found: {df.columns.tolist()}")

    contents = {col: set(df[col].dropna()) for col in df.columns}
    upset_data = from_contents(contents)
    
    # Plot UpSet
    upset = UpSet(
        upset_data,
        subset_size='count',
        facecolor='skyblue',
        show_counts=True
    )

    fig = plt.figure(figsize=(10, 6))
    upset.plot(fig=fig)

    # Add count labels
    bar_ax = fig.axes[0]
    for bar in bar_ax.containers:
        bar_ax.bar_label(bar, fontsize=9, padding=3)

    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, "upset_plot.png"), dpi=300)
    fig.savefig(os.path.join(output_dir, "upset_plot.pdf"))
    plt.show()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate UpSet plot from Excel file")
    parser.add_argument("--excel", required=True, help="Path to the input Excel file")
    parser.add_argument("--out", default="upset_output", help="Output directory (default: upset_output)")
    args = parser.parse_args()

    generate_upset_plot(args.excel, args.out)
