# # import numpy as np
# # import matplotlib.pyplot as plt
# # import seaborn as sns
# # import pandas as pd
# # n_rows = 600
# # data = {
# #     'brand': np.random.choice(['Apple', 'Samsung', 'Xiaomi', 'Google', 'Huawei'], n_rows),
# #     'price_usd': np.random.normal(800, 300, n_rows).clip(100, 2000), # Цена
# #     'rating': np.random.uniform(3.0, 5.0, n_rows),                  # Рейтинг
# #     'ram_gb': np.random.choice([4, 6, 8, 12, 16], n_rows),          # Оперативка
# #     'storage_gb': np.random.choice([64, 128, 256, 512], n_rows),    # Память
# #     'is_5g': np.random.choice(['Yes', 'No'], n_rows, p=[0.7, 0.3])  # Поддержка 5G
# # }
# # df = pd.DataFrame(data)
# #
# # #приведение типов
# # df['brand'] = df['brand'].astype('category')
# # df['is_5g'] = df['is_5g'].astype('category')
# # df['ram_gb'] = df['ram_gb'].astype(int)
# #
# # print(df.isna().sum())
# # print(df.duplicated().sum())
# # print(df.dtypes)
# #
# # sns.set_theme(style="whitegrid")
# # fig, axes = plt.subplots(2, 2, figsize=(15, 12))
# #
# # # Histplot
# # sns.histplot(df['price_usd'], kde=True, ax=axes[0, 0], color='skyblue')
# # axes[0, 0].set_title('Распределение цен (Hist/KDE)')
# #
# # # Scatterplot
# # sns.scatterplot(data=df, x='price_usd', y='rating', hue='brand', ax=axes[0, 1])
# # axes[0, 1].set_title('Связь цены и рейтинга')
# #
# # # Boxplot
# # sns.boxplot(data=df, x='brand', y='price_usd', hue='is_5g', ax=axes[1, 0])
# # axes[1, 0].set_title('Разброс цен по брендам и 5G')
# #
# # # Heatmap
# # corr = df.select_dtypes(include=['number']).corr()
# # sns.heatmap(corr, annot=True, cmap='coolwarm', ax=axes[1, 1])
# # axes[1, 1].set_title('Тепловая карта корреляций')
# #
# # plt.tight_layout()
# # plt.show()
#
#
#
#
#
#
#
#
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# n_rows = 600
# data = {
#     'brand': np.random.choice(['Apple', 'Samsung', 'Xiaomi', 'Google', 'Huawei'], n_rows),
#     'price_usd': np.random.normal(800, 300, n_rows).clip(100, 2000), # Цена
#     'rating': np.random.uniform(3.0, 5.0, n_rows),                  # Рейтинг
#     'ram_gb': np.random.choice([4, 6, 8, 12, 16], n_rows),          # Оперативка
#     'storage_gb': np.random.choice([64, 128, 256, 512], n_rows),    # Память
#     'is_5g': np.random.choice(['Yes', 'No'], n_rows, p=[0.7, 0.3])  # Поддержка 5G
# }
# df = pd.DataFrame(data)
#
# #приведение типов
# df['brand'] = df['brand'].astype('category')
# df['is_5g'] = df['is_5g'].astype('category')
# df['ram_gb'] = df['ram_gb'].astype(int)
# print(df.isna().sum())
# print(df.duplicated().sum())
# print(df.dtypes)
#
# sns.set_theme(style="whitegrid")
# fig, axes = plt.subplots(2, 2, figsize=(15, 12))
# # Scatter Plot
# fig1 = px.scatter(df, x="price_usd", y="rating", color="brand",
#                   title="Plotly: Цена vs Рейтинг (Интерактивно)")
# fig1.show()
# # Line Plot (Средняя цена по брендам)
# avg_price = df.groupby('brand', observed=True)['price_usd'].mean().reset_index()
# fig2 = px.line(avg_price, x='brand', y='price_usd', markers=True, title="Plotly: Средняя цена по брендам")
# fig2.show()
# # Bar Chart (Количество моделей с 5G)
# count_5g = df.groupby(['brand', 'is_5g'], observed=True).size().reset_index(name='count')
# fig3 = px.bar(count_5g, x='brand', y='count', color='is_5g', barmode='group', title="Plotly: Наличие 5G по брендам")
# fig3.show()
# # Heatmap
# corr = df.select_dtypes(include=['number']).corr()
# fig4 = px.imshow(corr, text_auto=True, title="Plotly: Корреляционная матрица")
# fig4.show()
# # Интерактивный элемент (Dropdown для фильтрации по Бренду)
# brands = ['All'] + df['brand'].unique().tolist()
# buttons = []
# for brand in brands:
#     if brand == 'All':
#         visible = [True] * len(df)
#     else:
#         visible = (df['brand'] == brand).tolist()
#     buttons.append(dict(
#         method='restyle',
#         label=brand,
#         args=[{'visible': [True] if brand == 'All' else (df['brand'] == brand).values}]
#     ))