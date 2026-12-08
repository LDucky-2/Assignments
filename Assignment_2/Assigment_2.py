import numpy
import pandas
import plotly.express as px
import plotly.graph_objects as go


# Fetching Dataset and making the dataframe
Date_dataset_main = pandas.read_excel("Assignment_2/Date_fruit_dataset/Date_Fruit_Datasets/Date_Fruit_Datasets.xlsx")
Date_dataset = Date_dataset_main.iloc[:, lambda Date_dataset: [0,1,2,-1]]

# Converting to numpy array
Date_features = Date_dataset.iloc[:,:3].to_numpy()
Labels, Date_class = pandas.factorize(Date_dataset.iloc[:, 3])
Dataset = numpy.column_stack((Date_features, Labels.reshape(-1, 1)))
Date_class = list(Date_class)

# 2D Plot
Figure_2D = px.scatter(Date_dataset,
                       x = "AREA",
                       y = "PERIMETER",
                       color = "Class",
                       symbol = "Class")
Figure_2D.update_layout(title = "Date Fruit Dataset")
Figure_2D.show()

# Getting mean values of dimensions for each class of dates and making a new dataframe containing the mean date of each class.
Mean_data_list = []
for Class in Date_class:
    Queried_dataset = Date_dataset.query("Class == @Class")
    Mean_data_list.append({
        "AREA": Queried_dataset["AREA"].mean(),
        "PERIMETER": Queried_dataset["PERIMETER"].mean(),
        "MAJOR_AXIS": Queried_dataset["MAJOR_AXIS"].mean(),
        "Class": Class
    })
Mean_dataset = pandas.DataFrame(data = Mean_data_list)


# Making the 2D mean plot and adding its traces to the original 2D plot
Figure_2D_mean_plot = px.scatter(Mean_dataset,
                                 x = "AREA",
                                 y = "PERIMETER",
                                 color = "Class",
                                 symbol = "Class",
                                 )
Figure_2D_mean_plot.update_traces(marker=dict(size=20))

for trace in Figure_2D_mean_plot.data:
    Figure_2D.add_trace(trace)

Figure_2D.show()

Date_dataset_normalized = Date_dataset.copy()
for column in ["AREA", "PERIMETER", "MAJOR_AXIS"]:
    min_val = Date_dataset_normalized[column].min()
    max_val = Date_dataset_normalized[column].max()
    Date_dataset_normalized[column] = (Date_dataset_normalized[column] - min_val) / (max_val - min_val)

print("Normalized Dataset:", Date_dataset_normalized)

# Creating the centered_dataset
Centered_dataset = Date_dataset.copy()
Centered_dataset[["AREA", "PERIMETER", "MAJOR_AXIS"]] = Centered_dataset[["AREA", "PERIMETER", "MAJOR_AXIS"]].astype(float)
for index,Class in enumerate(Date_class):
    Centered_dataset.loc[Centered_dataset["Class"] == Class, "AREA"] -= Mean_data_list[index]["AREA"]
    Centered_dataset.loc[Centered_dataset["Class"] == Class, "PERIMETER"] -= Mean_data_list[index]["PERIMETER"]
    Centered_dataset.loc[Centered_dataset["Class"] == Class, "MAJOR_AXIS"] -= Mean_data_list[index]["MAJOR_AXIS"]
    

# 2D Plot of centered dataset
Figure_2D2 = px.scatter(Centered_dataset,
                       x = "AREA",
                       y = "PERIMETER",
                       color = "Class",
                       symbol = "Class")
Figure_2D2.update_layout(title = "Centered data")
Figure_2D2.show()


Centered_dataset_normalized = Centered_dataset.copy()
for column in ["AREA", "PERIMETER", "MAJOR_AXIS"]:
    min_val = Centered_dataset_normalized[column].min()
    max_val = Centered_dataset_normalized[column].max()
    Centered_dataset_normalized[column] = (Centered_dataset_normalized[column] - min_val) / (max_val - min_val)

Figure_2D_centered_normalized = px.scatter(Centered_dataset_normalized,
                                          x = "AREA",
                                          y = "PERIMETER",
                                          color = "Class",
                                          symbol = "Class")
Figure_2D_centered_normalized.update_layout(title = "Centered and Normalized Data")


# Plotting the line l = span{[-1.75, 1.75]^T} (x1 = -x2) on the centered 2D plot
Line_vector_2D = numpy.array([-1.75, 1.75])
Line_x = numpy.linspace(Centered_dataset_normalized["AREA"].min(), Centered_dataset_normalized["AREA"].max(), 100)
Line_y = -Line_x

Figure_2D_centered_normalized.add_trace(go.Scatter(x = Line_x,
                               y = Line_y,
                               mode = "lines",
                               name = "Line l (x1 = -x2)",
                               line = dict(color = "black")))

# Projecting centered 2D data points onto line l and plotting with smaller shapes
Centered_2D_features = Centered_dataset_normalized[["AREA", "PERIMETER"]].to_numpy()
Proj_2D_scalars = (Centered_2D_features @ Line_vector_2D) / (Line_vector_2D @ Line_vector_2D)
Projected_2D_features = numpy.outer(Proj_2D_scalars, Line_vector_2D)

Projected_2D_dataset = Centered_dataset_normalized.copy()
Projected_2D_dataset[["AREA", "PERIMETER"]] = Projected_2D_features

Figure_2D_projected = px.scatter(Projected_2D_dataset,
                                 x = "AREA",
                                 y = "PERIMETER",
                                 color = "Class",
                                 symbol = "Class")
Figure_2D_projected.update_traces(marker=dict(size=4), showlegend=False)

for trace in Figure_2D_projected.data:
    Figure_2D_centered_normalized.add_trace(trace)

Figure_2D_centered_normalized.show()

# 3D Plot
Figure_3D = px.scatter_3d(Date_dataset,
                          x = "AREA",
                          y = "PERIMETER",
                          z = "MAJOR_AXIS",
                          color = "Class",
                          symbol = "Class")
Figure_3D.update_layout(title = "Date Fruit Dataset - 3D")
Figure_3D.show()

# Making the 3D mean plot and adding its traces to the original 3D plot
Figure_3D_mean_plot = px.scatter_3d(Mean_dataset,
                                    x = "AREA",
                                    y = "PERIMETER",
                                    z = "MAJOR_AXIS",
                                    color = "Class",
                                    symbol = "Class")
Figure_3D_mean_plot.update_traces(marker = dict(size = 20))

for trace in Figure_3D_mean_plot.data:
    Figure_3D.add_trace(trace)

Figure_3D.show()

# 3D Plot of centered dataset
Figure_3D_centered = px.scatter_3d(Centered_dataset,
                                   x = "AREA",
                                   y = "PERIMETER",
                                   z = "MAJOR_AXIS",
                                   color = "Class",
                                   symbol = "Class")
Figure_3D_centered.update_layout(title = "Centered data - 3D")

# Plotting the plane spanned by [1, -2, 1]^T and [2, 1, 0]^T
Plane_vector_1 = numpy.array([1, -2, 1])
Plane_vector_2 = numpy.array([2, 1, 0])
Plane_basis = numpy.column_stack((Plane_vector_1, Plane_vector_2))
Projection_matrix_3D = Plane_basis @ numpy.linalg.inv(Plane_basis.T @ Plane_basis) @ Plane_basis.T

Centered_3D_features = Centered_dataset[["AREA", "PERIMETER", "MAJOR_AXIS"]].to_numpy()
Maximum_plane_extent = numpy.max(numpy.abs(Centered_3D_features))
Plane_parameter = numpy.linspace(-Maximum_plane_extent, Maximum_plane_extent, 30)
Plane_x = []
Plane_y = []
Plane_z = []

for Parameter_1 in Plane_parameter:
    for Parameter_2 in Plane_parameter:
        Plane_point = Parameter_1 * Plane_vector_1 + Parameter_2 * Plane_vector_2
        Plane_x.append(Plane_point[0])
        Plane_y.append(Plane_point[1])
        Plane_z.append(Plane_point[2])

Figure_3D_centered.add_trace(go.Mesh3d(x = Plane_x,
                                       y = Plane_y,
                                       z = Plane_z,
                                       opacity = 0.35,
                                       color = "yellow",
                                       name = "Projection plane",
                                       showlegend = True))

# Projecting centered 3D data points onto the plane
Projected_3D_features = (Projection_matrix_3D @ Centered_3D_features.T).T

Projected_3D_dataset = Centered_dataset.copy()
Projected_3D_dataset[["AREA", "PERIMETER", "MAJOR_AXIS"]] = Projected_3D_features

Figure_3D_projected = px.scatter_3d(Projected_3D_dataset,
                                    x = "AREA",
                                    y = "PERIMETER",
                                    z = "MAJOR_AXIS",
                                    color = "Class",
                                    symbol = "Class")
Figure_3D_projected.update_traces(marker = dict(size = 4), showlegend = False)

for trace in Figure_3D_projected.data:
    Figure_3D_centered.add_trace(trace)

Figure_3D_centered.show()


# Numeric Data Analysis
# Fetching the wheat seeds dataset and converting it to a numpy array
Seeds_dataset = pandas.read_csv("Assignment_2/seeds_dataset.txt",
                                sep = r"\s+",
                                header = None,
                                names = ["AREA",
                                         "PERIMETER",
                                         "COMPACTNESS",
                                         "LENGTH",
                                         "WIDTH",
                                         "ASYMMETRY_COEFFICIENT",
                                         "GROOVE_LENGTH",
                                         "CLASS"])

Seeds_features = Seeds_dataset.iloc[:, :-1].to_numpy()

# Computing the multivariate mean vector
Seeds_mean_vector = numpy.mean(Seeds_features, axis = 0)

# Centering the data matrix
Seeds_centered = Seeds_features - Seeds_mean_vector

# Computing the sample covariance matrix as X_c^T X_c / (N - 1)
Sample_covariance_matrix = (Seeds_centered.T @ Seeds_centered) / (Seeds_features.shape[0] - 1)

# Computing the correlation between Attributes 1 and 2 using centered vector cosine
Attribute_1 = Seeds_centered[:, 0]
Attribute_2 = Seeds_centered[:, 1]
Attribute_correlation = (Attribute_1 @ Attribute_2) / (
    numpy.sqrt(Attribute_1 @ Attribute_1) * numpy.sqrt(Attribute_2 @ Attribute_2)
)

print("Wheat Seeds Dataset:")
print(Seeds_dataset)
print("\nMultivariate Mean Vector:")
print(Seeds_mean_vector)
print("\nSample Covariance Matrix:")
print(Sample_covariance_matrix)
print("\nCorrelation Between Attributes 1 and 2:")
print(Attribute_correlation)

Figure_seeds_scatter = px.scatter(Seeds_dataset,
                                  x = "AREA",
                                  y = "PERIMETER",
                                  title = "Wheat Seeds Attributes 1 and 2")
Figure_seeds_scatter.show()
