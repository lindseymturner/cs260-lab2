"""
CS260 Lab 2: TODO description
Author: Lindsey & Kripa
Date: Sep 14
"""

# python libraries
import matplotlib.pyplot as plt
import numpy as np
import sys

################################################################################
# MAIN
################################################################################

def main():
    # TODO
    years = []
    ice_extent = []
    sea_ice_1979_2012 = open('data/sea_ice_1979-2012.csv', 'r')
    for line in sea_ice_1979_2012:
        tokens = line.split(',')
        years.append(int(tokens[0]))
        ice_extent.append(float(tokens[1]))
    print(years)
    print(ice_extent)
    
    plt.scatter(years, ice_extent, color='pink')
    plt.ylim(bottom=0)
    plt.xlabel('Year')
    plt.ylabel('September Sea Ice Extent (millions of square KM)')
    plt.title('September Sea Ice Extent 1979-2012')
    plt.savefig('figures/plot_sea_ice_1979-2012.pdf', format='pdf') 

    x = np.linspace(1979, 2013, 34)
    deg_1_coef = [190.5038227644984, -0.09224446142042844]
    deg_2_coef = [-15150.155305067638, 15.283380627913214, -0.0038525745647042583]
    
    y_deg_1 = 190.5 - .0922*x
    y_deg_2 = -15150.2 + 15.2834*x - 0.003852578*x*x
    my_line1 = plt.plot(x, y_deg_1, label='y = 190.5 - .0922x')
    my_line2 = plt.plot(x, y_deg_2, label='y = -15150.2 + 15.2834x - 0.003852578x²')
    plt.legend()
    plt.savefig('figures/part2_deg1&2.pdf', format='pdf')
    my_line1[0].remove()
    my_line2[0].remove()
    
    plt.clf()

    #residual for y_deg_1
    residual1 = []
    residual2 = []
    item = 0 
    for value in x:
        diff1 = ice_extent[item] - (190.5 - .0922*value)
        diff2 = ice_extent[item] - (-15150.2 + 15.2834*value - 0.003852578*value*value)
        residual1.append(diff1)
        residual2.append(diff2)
        item = item + 1
    print(residual1)
    print(residual2) 
    
    
    '''
    ##Finding Best Model 
    resi1 = []
    resi2 = []
    i = 0 
    for value in x:
        diff1 = ice_extent[i] - (190.5 - .0922*value)
        diff2 = ice_extent[i] - (-15150.2 + 15.2834*value - 0.003852578*value*value)
        diffwabs1 = abs(diff1)
        diffwabs2 = abs(diff2)
        resi1.append(diffwabs1)
        resi2.append(diffwabs2)
        i = i + 1
    sum1 = sum(resi1)
    print(sum1)
    sum2 = sum(resi2)
    print(sum2)
    '''
    
    plt.scatter(years, residual1, color='pink')
    plt.xlabel('Year')
    plt.ylabel('Residual')
    plt.title('Residual Sea Ice Extent 1979-2012')
    plt.savefig('figures/part2_residuals1.pdf', format='pdf')  
    plt.clf()
    
    plt.scatter(years, residual2, color='pink')
    plt.xlabel('Year')
    plt.ylabel('Residual')
    plt.title('Residual Sea Ice Extent 1979-2012')
    plt.savefig('figures/part2_residuals2.pdf', format='pdf')  
    plt.clf()
    
    years1 = []
    ice_extent1 = []
    sea_ice_2013_2020 = open('data/sea_ice_2013-2020.csv', 'r')
    for line in sea_ice_2013_2020:
        tokens = line.split(',')
        years1.append(int(tokens[0]))
        ice_extent1.append(float(tokens[1]))
    print(years1)
    print(ice_extent1)
    

    plt.scatter(years, ice_extent, color='pink')
    plt.scatter(years1, ice_extent1, color='lightgreen')
    plt.ylim(bottom=0)
    plt.xlabel('Year')
    plt.ylabel('September Sea Ice Extent (millions of square KM)')
    plt.title('September Sea Ice Extent 1979-2020')
    plt.savefig('figures/plot_sea_ice_1979-2020.pdf', format='pdf') 
    
    x = np.linspace(1979, 2020, 42)
    deg_1_coef = [190.5038227644984, -0.09224446142042844]
    deg_2_coef = [-15150.155305067638, 15.283380627913214, -0.0038525745647042583]
    
    y_deg_1 = 190.5 - .0922*x
    my_line1 = plt.plot(x, y_deg_1, label='y = 190.5 - .0922x')
    plt.legend()
    plt.savefig('figures/part3_pred1.pdf', format='pdf')
    my_line1[0].remove()    
    
    
    y_deg_2 = -15150.2 + 15.2834*x - 0.003852578*x*x  
    my_line2 = plt.plot(x, y_deg_2, label='y = -15150.2 + 15.2834x - 0.003852578x²')
    plt.legend()
    plt.savefig('figures/part3_pred2.pdf', format='pdf') 
    my_line2[0].remove()
    plt.clf()   
    

    
    
    

################################################################################
# HELPER FUNCTIONS
################################################################################

# TODO add

if __name__ == "__main__":
    main()
