import numpy as np
import matplotlib.pyplot as plt

# Function to read RMSD data from xvg file
def read_xvg(file_path):
    data = np.genfromtxt(file_path, skip_header=24)
    return data[:, 0], data[:, 1]  # Assuming first column is time and second column is RMSD

# List of file paths for RMSD xvg files
file_paths = ['rmsd1.xvg', 'rmsd2.xvg', 'rmsd3.xvg']  # Update with your file paths
labels = ['cognate', 'Homogentisic acid', 'DHBA']  # Update with your desired labels

# Read data from each file
data = [read_xvg(file) for file in file_paths]

# Plotting
plt.figure(figsize=(5, 3))  # Adjust size as needed

for label, (time, rmsd) in zip(labels, data):
    plt.plot(time, rmsd, label=label)  

plt.xlabel('ns')
plt.ylabel('RMSD (nm)')
plt.title('Comparison of RMSD from Multiple Files')
plt.legend()
plt.grid(True)  # Add grid lines if needed

# Set y-axis limits from 0 to 1
plt.ylim(0, 1)

plt.tight_layout()

# Display or save the plot
plt.show()  # Display the plot
# plt.savefig('rmsd_comparison.png')  # Save the plot to a file

