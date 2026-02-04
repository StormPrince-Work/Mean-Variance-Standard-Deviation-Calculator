import numpy as np

def calculate(list):
    list_array = np.array(list)
    if len(list_array) == 9:
        # Reshaping list to 3x3 matrix.
        matrix = (list_array).reshape(3,3)
        # Calculates the mentioned metric on the columbs, rows and flattened list respectively.
        max_vals = [np.max(matrix, axis = 0).tolist(), np.max(matrix, axis = 1).tolist(), np.max(list_array)]
        min_vals = [np.min(matrix, axis = 0).tolist(), np.min(matrix, axis = 1).tolist(), np.min(list_array)]
        variance = [np.var(matrix,  axis = 0).tolist(), np.var(matrix, axis = 1).tolist(), np.var(list_array)]
        sum_vals = [np.sum(matrix, axis = 0).tolist(), np.sum(matrix, axis = 1).tolist(), np.sum(list_array)]
        sd = [np.std(matrix, axis = 0).tolist(), np.std(matrix, axis = 1).tolist(), np.std(list_array)]
        mean = [np.mean(matrix, axis = 0).tolist(), np.mean(matrix, axis = 1).tolist(), np.mean(list_array)]
        # Creates dictionary containing the results
        metrics_dict = {
                'mean': mean,
                'variance': variance,
                'standard deviation': sd,
                'max': max_vals,
                'min': min_vals,
                'sum': sum_vals
        }
        return metrics_dict
    else:
        raise ValueError("List must contain nine numbers.")

