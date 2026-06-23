# -*- coding: utf-8 -*-
"""
Created on Wed Dec 15 00:25:28 2021

@author: Duncan McArthur
"""

#from os.path import join

import numpy as np

__all__ = ['get_f_atm','make_f_atm','default_datafile']

###############################################################################

def make_f_atm(datafile,wl):
    """
    Make an atmospheric transmission efficiency (loss) function by 
    interpolating MODTRAN data.

    Parameters
    ----------
    datafile : string
        Name of MODTRAN data path/file.
    wl : float
        The specific wavelength (nm).

    Returns
    -------
    f_atm : function
        Atmospheric transmissvity function.

    """
    # Read the data file header
    try:
        with open(datafile,'rt') as fp:
            header = fp.readline().strip().replace('#','').replace(' nm','')
            cols   = header.split(',') # Split input line by commas
    except:
        raise FileNotFoundError(datafile)
    # Find wavelength data column from header 
    iwl  = cols.index(str(int(wl)))
    
    # Read in data as an array excluding the header
    data = np.loadtxt(datafile,skiprows=1,usecols=(0,iwl,),delimiter=',')

    # Generate interpolated MODTRAN atmospheric data
    from scipy.interpolate import interp1d
    # Generate interpolation function
    f_atm = interp1d(np.radians(data[:,0]), data[:,1])
    return f_atm

#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

def make_f_atm_local(wl):
    """
    Make an atmospheric transmission efficiency (loss) function by 
    interpolating MODTRAN data from a local file.
        \lambda \in[785,850] nm, in steps of 5 nm.

    Parameters
    ----------
    wl : float
        The specific wavelength (nm).

    Returns
    -------
    f_atm : function
        Atmospheric transmissvity function.

    """
    from .MODTRAN_data import get_atm_data
    elev, loss = get_atm_data(wl) # Get data from local file
    # Generate interpolated MODTRAN atmospheric data
    from scipy.interpolate import interp1d
    f_atm = interp1d(np.radians(elev), loss)
    return f_atm

#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

def default_datafile():
    return 'MODTRAN_wl_785.0-850.0-5.0nm_h1_500.0km_h0_0.0km_elevation_data.csv'

#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

def get_f_atm(cc, atm_file='./channel/atmosphere/Transmittance.csv'):
    """
    Returns an atmospheric transmissivity function based on cloud cover.

    Parameters
    ----------
    cc : float
        Cloud cover value (e.g., 0.0 to 1.0).
    atm_file : str
        Path to CSV file with atmospheric transmittance data.

    Returns
    -------
    f_atm : function
        Interpolated transmittance function: f(elevation_angle_in_radians)
    """
    import pandas as pd
    from scipy.interpolate import interp1d
    import numpy as np

    df = pd.read_csv(atm_file)

    # First column should be elevation angle (0–90 degrees)
    elev = df.iloc[:, 0].values

    # Cloud cover columns should be like "0.0", "0.5", "1.0", etc.
    cc_key = str(cc)
    if cc_key not in df.columns:
        raise ValueError(f"Cloud cover {cc} not found in file: {atm_file}")

    loss = df[cc_key].values

    # print(loss)

    # Interpolated transmittance function (expects radians as input)
    f_atm = interp1d(np.radians(elev), loss)#, bounds_error=False, fill_value="extrapolate")
    return f_atm