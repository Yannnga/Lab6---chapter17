"""
Program Name: lab6 - Plot GitHub Repositories for Java
Author: Xinyi Yang
Purpose: Use Plotly to retrieve and visualize the
         most-starred Java repositories on GitHub.
Starter/Resources: Python Crash Course, 3rd Edition,
                   Chapter 17, python_repos_visual.py
Date Updated: December 16, 2026
"""
import requests
import plotly.express as ex

# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += "?q=language:java+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")

# Process overall results.
response_dict = r.json()
print(f"Complete results: {not response_dict['incomplete_results']}")

# Process repository information.
repo_dicts = response_dict['items']
repo_names, stars, hover_texts = [], [], []
for repo_dict in repo_dicts:
    repo_names.append(repo_dict['name'])
    stars.append(repo_dict['stargazers_count'])

    #build hover texts
    owner = repo_dict['owner']['login']
    description = repo_dict['description']
    hover_text = f"{owner}<br />{description}"
    hover_texts.append(hover_text)

# Make visualization.
title = 'Most-Starred Java Projects on GitHub'
labels = {'x': 'Repository', 'y': 'Stars'}
fig = ex.bar(x=repo_names, y=stars, title = title, labels = labels, hover_name = hover_texts)

#set the  background and bar's colors, also set font sizes
fig.update_layout(title_font_size=28, xaxis_title_font_size=20,
        yaxis_title_font_size=20, plot_bgcolor='White', paper_bgcolor='White')
fig.update_traces(marker_color= stars, marker_colorscale = 'Purples', marker_opacity=0.6)
#save html
fig.write_html('java_repos.html')
fig.show()
