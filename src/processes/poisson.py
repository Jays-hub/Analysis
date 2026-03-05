import numpy as np

def simulatePoissonProcess(lambdaRate, T):
    """
    Simulate a homogeneous Poisson process.

    Parameters
    ----------
    lambdaRate : float
        Event rate (events per unit time)
    T : float
        Time horizon

    Returns
    -------
    times: list
        Event arrival times
    """
    
    t = 0.0
    times = []

    while t < T: 
            interarrival = np.random.exponential(1 / lambdaRate)
            t += interarrival
            
            if t <= T:
                  times.append(t)

    return times