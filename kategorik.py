# -*- coding: utf-8 -*-
"""
Created on Wed Sep 24 00:20:47 2025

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

ulke = veriler.iloc[:,0:1].values
print(ulke)

from sklearn import preprocessing

le = preprocessing.LabelEncoder()

ulke[:,0] = le.fit_transform(veriler.iloc[:,0])
print(ulke)

ohe = preprocessing.OneHotEncoder()
ulke = ohe.fit_transform(ulke).toarray()
print(ulke)

