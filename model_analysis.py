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
    

    #Part 4 
    y_axis = []
    x_axis = []
    regression_train = open('data/regression_train.csv', 'r')
    for line in regression_train:
        tokens = line.split(',')
        x_axis.append(float(tokens[0]))
        y_axis.append(float(tokens[1]))
    print(x_axis)
    print(y_axis)
    
    
    deg_0_coef = [1.13010595]
    deg_1_coef = [2.4464070947147207, -2.816353589568698]
    deg_2_coef = [2.522610178119313, -3.27003073191282, 0.4743087284609393]
    deg_3_coef = [1.2231425230496584, 10.649616212253513, -34.083679747347574, 23.590230897814727]
    deg_4_coef = [0.8075214798200756, 17.32934850900337, -62.32907523274797, 66.75220156315058, -21.61184507602993]
    deg_5_coef = [1.1537400009153576, 9.784042834672174, -14.963934203443742, -54.05134690879839, 111.9406595086277, -53.20467363235635]
    deg_6_coef = [1.6031281515537332, -2.212955964351817, 87.09165569133722, -440.6384252637192, 832.5418657076268, -698.5859135919, 221.439066525518]
    deg_7_coef = [1.0048620515132924, 17.4112052205856, -133.45588391947206, 713.2351017847259, -2320.831952624806, 3938.208550304347, -3249.3507974432723, 1036.2869129041017]
    deg_8_coef = [0.8889729225247591, 21.927863684690806, -196.3956341264095, 1135.1023058754872, -3863.15628401735, 7177.078002707203, -7143.712758937181, 3524.932857125692, -654.5246542101304]
    deg_9_coef = [6.455577860121968, -214.55025432038786, 3518.6484115354933, -28016.264919570815, 126197.74461140906, -343436.25785927917, 574211.0815161027, -575789.2765246094, 317309.99905972165, -73803.67907566673]
    deg_10_coef = [5.571266255808752, -173.07147738443035, 2771.613686468927, -21023.423222254118, 87668.04317051847, -210606.67961073387, 280101.8712329003, -158297.13764038868, -49517.323077016044, 107648.64893355407, -38599.19918692205]
    
    total_coef = [deg_0_coef,deg_1_coef, deg_2_coef, deg_3_coef, deg_4_coef, deg_5_coef, deg_6_coef, 
                   deg_7_coef, deg_8_coef, deg_9_coef, deg_10_coef]
    
    for d in [0, 1, 2,10]:   
        coefs = total_coef[d]
        y_pred = []
        for x in x_axis:
            total = 0
            for power in range(len(coefs)):
                total += coefs[power] * (x ** power)
            y_pred.append(total) 
            
    plt.scatter(x_axis, y_axis, color="blue")
    plt.plot(x_axis, y_pred, label="degree")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Fitting with Toy Data")
    plt.legend()
    plt.savefig(f"figures/part4_deg{d}.pdf")
    plt.clf()
    
    
    
    

################################################################################
# HELPER FUNCTIONS
################################################################################

# TODO add

if __name__ == "__main__":
    main()
