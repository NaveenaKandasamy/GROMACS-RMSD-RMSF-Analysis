import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['lines.linewidth'] = 5.0
# Function to read RMSF data from xvg file
def read_xvg(file_name):
    data = np.genfromtxt(file_name, skip_header=24)
    return data[:, 0], data[:, 1]  # Assuming first column is time and second column is RMSF

# List of file names for RMSF xvg files in the current directory
file_names = ['rmsfcognate100.xvg', 'rmsf500H.xvg', 'rmsf500D.xvg']  # Update with your file names
labels = ['cognate', 'Homogentisic acid', 'DHBA']  # Update with your desired labels

# Read data from each file
data = [read_xvg(file_name) for file_name in file_names]

# Plotting
plt.figure(figsize=(5, 3))  # Adjust size as needed

for label, (time, rmsf) in zip(labels, data):
    plt.plot(time, rmsf, label=label)

plt.xlabel('Residue')
plt.ylabel('RMSF nm')
plt.title(false)
plt.legend()
plt.grid(false)
plt.tight_layout()

# Display or save the plot
plt.show()  # Display the plot
# plt.savefig('rmsf500all.jpg')  # Save the plot to a file

