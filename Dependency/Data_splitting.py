import pandas    

def selecting():
    #reading cleaned file
    dataset = pandas.read_csv("./Dataset/Clean_UK_Accident.csv")

    #selecting 10k value / class
    dataset = dataset.groupby('Accident_Severity').sample(n=15000)

    #splitting data
    data_training = dataset.groupby('Accident_Severity').sample(frac=0.8)
    data_testing = dataset.drop(data_training.index)

    print(data_training['Accident_Severity'].value_counts())
    print(data_testing['Accident_Severity'].value_counts())

    return({"training_data":data_training,"testing_data":data_testing})

def targeting(dataset):

    training_data_X = dataset["training_data"].loc[ : , dataset["training_data"].columns != "Accident_Severity"]
    training_data_Y = dataset["training_data"]["Accident_Severity"]
    
    testing_data_X = dataset["testing_data"].loc[ : , dataset["testing_data"].columns != "Accident_Severity"]
    testing_data_Y = dataset["testing_data"]["Accident_Severity"]

    return({"training_data_X":training_data_X,"training_data_Y":training_data_Y,"testing_data_X":testing_data_X,"testing_data_Y":testing_data_Y})

def normalization(training, testing):
    training = training.copy()
    testing = testing.copy()
    for column in training.columns.to_list():
        scale = training[column].abs().max()           # diviseur calculé sur le TRAIN uniquement
        if scale != 0:                                 # évite une division par 0
            training[column] = training[column] / scale
            testing[column] = testing[column] / scale  # même diviseur appliqué au test
    return training, testing
