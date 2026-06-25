import pandas as pd


def parse_sweeps(sweeps_path="sweeps.csv"):
    """Parses data contained in a sweeps CSV.

    Reads in data from a sweeps CSV, which contains voltage and current data
    recorded from each current sweep. Returns an array of dictionaries that
    contain the relevant data from each individual sweep.

    Args:
        sweeps_path (str): The path to the sweeps CSV.

    Returns:
        A dictionary that contains the relevant data, with the following keys:

            "t": (float)
                The adjusted time from the start of the experiment, in seconds.
                This value is the time when the sweep *finishes*.

            "epoch": (float)
                The epoch (Unix) time of the sweep, in seconds. Again, this
                value is the time when the sweep *finishes*.

            "local": (pd.Timestamp)
                Human-readable local time (as a pd.Timestamp object) of when the
                sweep *finishes*.

            "sweep_df": (pd.DataFrame)
                A pandas DataFrame that contains the relevant data from the
                sweep, with the following columns:

                    "I": (float)
                        The measured current, in amps.

                    "V": (float)
                        The measured voltage, in volts.

        Each dictionary in the returned list corresponds to one sweep.
    """
    csv_df = pd.read_csv(sweeps_path)
    parsed_sweeps = []

    # Each sweep has two rows of data:
    for i in range(0, len(csv_df), 2):
        row1 = csv_df.iloc[i]
        row2 = csv_df.iloc[i + 1]

        sweep_df = pd.DataFrame({"I": row1.values[3:], "V": row2.values[3:]})
        sweep_df.dropna(inplace=True)

        t = row2.values[0]
        epoch = row2.values[1]
        local = row2.values[2]

        parsed_sweeps.append(
            {
                "t": t,
                "epoch": epoch,
                "local": pd.to_datetime(local),
                "sweep_df": sweep_df,
            }
        )

    return parsed_sweeps


def parse_back_emf(back_emf_path="back_emf.csv"):
    """Parses data contained in a back_emf CSV.

    Reads in data from a back_emf CSV, which contains time and voltage data
    recorded from each back EMF measurement. Returns an array of dictionaries
    that contain the relevant data from each individual back EMF measurement.

    Args:
        back_emf_path (str): The path to the back_emf CSV.

    Returns:
        A dictionary that contains the relevant data, with the following keys:

            "t": (float)
                The adjusted time from the start of the experiment, in seconds.
                This value is the time when the back EMF measurement *starts*.

            "epoch": (float)
                The epoch (Unix) time of the back EMF measurement, in seconds.
                Again, this value is the time when the back EMF measurement
                *starts*.

            "local": (pd.Timestamp)
                Human-readable local time (as a pd.Timestamp object) of when the
                back EMF measurement *starts*.

            "back_emf_df": (pd.DataFrame)
                A pandas DataFrame that contains the relevant data from the
                back EMF measurement, with the following columns:

                    "t": (float)
                        The adjusted time from the start of the back EMF
                        measurement, in seconds. When t>=0, the power supply
                        is disabled.

                    "V": (float)
                        The measured voltage, in volts.

        Each dictionary in the returned list corresponds to one back EMF
        measurement.
    """
    csv_df = pd.read_csv(back_emf_path)
    parsed_back_emfs = []

    # Each back_emf has two rows of data:
    for i in range(0, len(csv_df), 2):
        row1 = csv_df.iloc[i]
        row2 = csv_df.iloc[i + 1]

        back_emf_df = pd.DataFrame({"t": row1.values[3:], "V": row2.values[3:]})
        back_emf_df.dropna(inplace=True)

        t = row2.values[0]
        epoch = row2.values[1]
        local = row2.values[2]

        parsed_back_emfs.append(
            {
                "t": t,
                "epoch": epoch,
                "local": pd.to_datetime(local),
                "back_emf_df": back_emf_df,
            }
        )

    return parsed_back_emfs
