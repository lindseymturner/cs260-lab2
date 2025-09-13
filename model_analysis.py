"""
CS260 Lab 2: TODO description
Author:
Date:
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

    x = np.linspace(1979, 2013, 5)
    deg_1_coef = [190.5038227644984, -0.09224446142042844]
    deg_2_coef = [-15150.155305067638, 15.283380627913214, -0.0038525745647042583]
    
    y_deg_1 = 190.5 - .0922*x
    y_deg_2 = -15150.2 + 15.2834*x - 0.003852578*x*x
    my_line1 = plt.plot(x, y_deg_1, label='y = 190.5 - .0922x')
    my_line2 = plt.plot(x, y_deg_2, label='y = -15150.2 + 15.2834x - 0.003852578x²')
    plt.savefig('figures/part2_deg1&2.pdf', format='pdf')
    my_line1[0].remove()
    my_line2[0].remove()
    
    plt.clf()




################################################################################
# HELPER FUNCTIONS
################################################################################

# TODO add

if __name__ == "__main__":
    main()
