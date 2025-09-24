# -*- coding: utf-8 -*-
"""
Created on Tue Sep 23 22:29:30 2025

@author: avser
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 

#veri yukleme
veriler = pd.read_csv("veriler.csv")

print(veriler)
#veri onisleme

boy = veriler[['boy']]
print(boy)

boykilo = veriler[['boy','kilo']]
print(boykilo)