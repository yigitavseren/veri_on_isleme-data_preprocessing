# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 22:50:46 2025

@author: avser
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 

#eksik veriler

veriler = pd.read_csv('eksikveriler.csv')
print(veriler)
#eksik verilerde sayı yapıcaksaksak eksik yerlere bütün sayıların ortalamasını alıp yazmak en mantıklı olur.

from sklearn.impute import SimpleImputer

imputer = SimpleImputer(missing_values=np.nan, strategy='mean')

Yas = veriler.iloc[:,1:4].values
print(Yas)
imputer = imputer.fit(Yas[:,1:4])
Yas[:,1:4] = imputer.transform(Yas[:,1:4])
print(Yas)