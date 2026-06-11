import pandas as pd
import joblib

def load_data(fname):
    """
    Function to load dataset from CSV file.

    Parameters
    ----------
    fname : str
        File CSV location.

    Returns
    -------
    data : pandas.DataFrame
        Dataset that already loaded from CSV file.
    """

    data = pd.read_csv(fname)
    print(f"Data shape: {data.shape}")
    return data

def split_dataset_by_time(data, non_train_size=0.2):
    """
    The function to split dataset into data train, data valid, 
    and data test based on chronological order.

    Paremeters
    ----------
    data : pandas.DataFrame
        Dataset containing feature/input and target.
    non_train_size : float, default = 0.2
        Proportion of data used as non-train set.

    Returns
    -------
    train_data : pandas.DataFrame
        Data set for training.
    valid_data : pandas.DataFrame
        Data set for tuning.
    test_data : pandas.DataFrame
        Data set for testing.
    """
    
    # Sort data by date
    data = data.sort_values(by="Date")

    # Split train data index
    train_split_index = int(len(data) * (1 - non_train_size))

    # Split data train and non-train
    train_data = data.iloc[:train_split_index]
    non_train_data = data.iloc[train_split_index:]

    # Split valid and test data index
    valid_test_index = int(len(non_train_data) * 0.5)

    # Split data valid and test
    valid_data = non_train_data.iloc[:valid_test_index]
    test_data = non_train_data.iloc[valid_test_index:]

    print(f"Train data shape: {train_data.shape}")
    print(f"Valid data sahpe: {valid_data.shape}")
    print(f"Test data shape: {test_data.shape}")


    return train_data, valid_data, test_data

def split_input_output(data, target_col, dataset_name="dataset"):
    """
    Function to split dataset to be input (X) and output (y).

    Parameters
    ----------
    data : pandas.DataFrame
        Dataset that contain feature and target.

    Returns
    -------
    X : pandas.DataFrame
        Dataset feature/input.
    y : pandas.Series
        Dataset target/output
    """

    X = data.drop(columns=[target_col])
    y = data[target_col]

    print(f"X {dataset_name} shape: {X.shape}")
    print(f"y {dataset_name} shape: {y.shape}")

    return X, y

def serialize_data(data, path):
    """
    The function to save serialize (object) Pythono into file.

    Parameters
    ----------
    data: object
        The Python object to be serialized (e.g. DataFrame, Series, array).
    path : str
        The location or file name where the object will be saved.

    Returns
    -------
    None
        This function does not return any value.
    """
    joblib.dump(data, path)

def deserialize_data(path):
    """
    The function to load (deserialized)
    Python objects from serialized data.

    Parameters
    ----------
    path : str
        The location or file name
        where the object is serialized.

    Returns
    -------
    data : object
        The deserialized Python object.
    """

    data = joblib.load(path)
    return data
