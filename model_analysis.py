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
    plt.clf()



################################################################################
# HELPER FUNCTIONS
################################################################################

# TODO add

if __name__ == "__main__":
    main()
