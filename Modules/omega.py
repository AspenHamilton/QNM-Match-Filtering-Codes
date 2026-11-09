# -*- coding: utf-8 -*-
"""
Created on Mon Jun 29 16:08:33 2026

@author: Aspen
"""

import qnm
import numpy as np

## FIND THE COMPLEX OMEGA FOR THE REMNANT BLACK HOLE

def w(modearr,sp):
    grav = qnm.modes_cache(s=-2, l=modearr[0], m=modearr[1], n=modearr[2])
    om, A, C = grav(a=sp)
    return om

## FIND THE COSINE COMPONENT OF THE RINGDOWN SIGNAL

def hc(t,ta,f):
    cos = np.exp(-t/ta)*np.cos(2*np.pi*t*f)
    return cos

## FIND THE SINE COMPONENT OF THE RINGDOWN SIGNAL

def hs (t,ta,f):
    sin = np.exp(-t/ta)*np.sin(2*np.pi*t*f)
    return sin

## FIND THE FREQUENCIES AND DAMPING TIMES ASSOCIATED WITH A RANGE OF MASSES AND SPINS

def ftran(modearr,ma,sp):
    fran = np.zeros((len(modearr),len(sp),len(ma)))
    taran = np.zeros((len(modearr),len(sp),len(ma)))
    j=0 #index for M
    k=0 #index for a
    o=0 #index for mode

    while k<len(sp):
        j=0
        while j<len(ma):
            o=0
            while o<len(modearr):
                omega = w(modearr[o],sp[k])
                fran[o,k,j] = omega.real/(2*np.pi*ma[j]) #frequency
                taran[o,k,j] = -ma[j]/(omega.imag) #damping time
                                
                o=o+1              
            j=j+1
        k=k+1
    return fran, taran
