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

# # 3D Plot
# Figure_3D = px.scatter_3d(Date_dataset,
#                           x = "AREA",
#                           y = "PERIMETER",
#                           z = "MAJOR_AXIS",
#                           color = "Class",
#                           symbol = "Class")
# Figure_3D.show()

# # Making the 3D mean plot and adding its traces to the original 3D plot
# Figure_3D_mean_plot = px.scatter_3d(Mean_dataset,
#                                     x = "AREA",
#                                     y = "PERIMETER",
#                                     z = "MAJOR_AXIS",
#                                     color = "Class",
#                                     symbol = "Class",
#                                     )
# Figure_3D_mean_plot.update_traces(marker=dict(size=20))

# for trace in Figure_3D_mean_plot.data:
#     Figure_3D.add_trace(trace)

# Figure_3D.show()

# # 3D Plot of centered dataset
# Figure_3D = px.scatter_3d(Centered_dataset,
#                        x = "AREA",
#                        y = "PERIMETER",
#                        z = "MAJOR_AXIS",
#                        color = "Class",
#                        symbol = "Class")
# Figure_3D.show()
