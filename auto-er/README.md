# Autonomous Electrorefining

This folder contains the **most up-to-date** and well documented version of the code used for BYU's molten salt Sn-Ni electrorefining.

Note: This version contains the refined code that was/is used in the machine-learning (ML) runs.

To view commits and the original code from the start of the project, see the original repository: [anderfuller/auto-er](https://github.com/anderfuller/auto-er).

Developed by Anderson Fuller: [anderson.fuller@byu.edu](mailto:anderson.fuller@byu.edu)

## Usage

In the top level directory, there are 2 important files:

* `main.py`: Main script that drives the whole ER process
* `power_supplies.py`: Specific to our Keysight programmable DC power supply and Keysight multimeters, can be refactored for other devices/communication protocols

To use this project:
1. Clone the repo or download the above files
2. Edit the IP addresses in `power_supplies.py`
3. Edit the ER procedure in `main.py`
4. Navigate to the directory containing those files 
5. Start the ER run by running: `python ./main.py`