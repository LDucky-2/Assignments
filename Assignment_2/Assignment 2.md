**Python/Numpy basics**

Dataset download and learn about characteristics

1. Download any dataset of your choice. 

2. Read the dataset using panda data frame. Convert to numpy array.  
3. You  should use plotly library to create interactive plots so tat we can rotate the plot. Reference:  https\://plotly.com/python/3d-scatter-plots/   
4. Plot the data points using the first two dimensions. Use different shapes (triangle, square, circle, diamond , ..., ....etc) to plot datapoints  for your  different classes. You should use the class information from class label and use them when you decide on shapes (see slide 6 and slide 10\)  
5. Calculate the mean data point for each class and show them with similar shape with the larger size over the above plot.   
6. Calculate the **centered version** of the first two dimensions using vector formula. Plot them in a new plot with tile: “Centered data”   
7. Now, plot a line (l) in this plot with line equation on the plot done in step 5\. The line is l  \= span{$\left[{-1.75\ 1.75\ }\right]$}. Therefore, the equation of the line is:  x1 \= \- x2  (See slide 10\)   
8. Now calculate the projection of each data points on the line l (spanned by the vector $\left[{-1.75\ 1.75\ }\right]$). And plot the projected point on the line using the same shape but smaller size. So all smaller shapes would be on the line. (See slide 10\)

In 3D:

1. Plot the data points using the first three dimensions.  
2. Use three different shapes (triangle, square, circle, diamonds, ... ... ... etc) to plot datapoints  for your different classes. You should use the class information from class label and use them when you decide on shapes (see slide 6 and slide 10\)  
3. Calculate the mean data point (3D) for each class and show them with similar shape with the larger size on the above plot.  
4. Calculate the **centered version of**   the first three dimensions. Plot centered data points in 3D in a new plot.   
5. Now, plot the plane (with yellow plane) spanned by two normal vector( \[1 \- 2,  1 \]T, \[2, 1, 0\]T )  on the plot done in step 4\.  
6. Now calculate the projection of each data point on the plane  (spanned by the vector ( \[1 \- 2,  1 \]T, \[2, 1, 0\]T ). And plot the projected point on the plane  using the same shape but smaller size in the plot done in step 4\. So all smaller shapes would be on the line  (See slide 10\)

**Numeric Data Analysis**

1. Download wheat seeds Dataset from [here](http://archive.ics.uci.edu/ml/machine-learning-databases/00236/seeds_dataset.txt).  

2. Read the dataset using panda data frame. Convert to numpy array.  
3. Discard the last class label column. We don’t need them.  
   

Write a script to answer the following questions.

1. Compute the multivariate mean vector using vector formulas  
2. Compute the sample covariance matrix as inner products between the columns of the centered data matrix (see **Eq. (2.38)** in chapter 2).  
3. Compute the correlation between Attributes 1 and 2 by computing the cosine of the angle between the centered attribute vectors. Use vector notations shown in class. Plot the scatter plot between these two attributes.
