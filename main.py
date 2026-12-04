import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
import time
from sorting import load_parcels, merge_sort
from knapsack import knapsack
from graph import load_graph, dijkstra, get_path
from route_optimizer import nearest_neighbor

st.set_page_config(page_title="SwiftRoute | Smart Courier", page_icon="📦", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Manrope:wght@700;800&display=swap');
html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
.stApp{background:#f7f3ed;color:#292622}
[data-testid="stSidebar"]{background:#292622}
[data-testid="stSidebar"] *{color:#f7f3ed!important}
.hero{background:linear-gradient(120deg,#3b332d,#76533f);padding:30px;border-radius:18px;color:#fff8ef;margin-bottom:22px}
.hero h1{font-family:'Manrope',sans-serif;font-size:2.1rem;margin:0}
.hero p{color:#eadbcd;margin:8px 0 0}
.tag{color:#a45d3d;font-weight:700;letter-spacing:.1em;font-size:.75rem}
div[data-testid="stMetric"]{background:#fffdf9;border:1px solid #e8ded2;padding:15px;border-radius:14px}
div.stButton>button{background:#a45d3d;color:white;border:0;border-radius:9px;font-weight:700}
div.stButton>button:hover{background:#87472f;color:white}
h1,h2,h3{font-family:'Manrope',sans-serif!important;color:#292622}
</style>
""", unsafe_allow_html=True)

try:
    parcels = load_parcels()
    graph = load_graph()
except Exception as e:
    st.error(f"Data loading error: {e}")
    st.stop()

df = pd.DataFrame(parcels)
pages = ["Overview", "Parcel Sorting", "Vehicle Load (Knapsack)", "Shortest Paths", "Route Planner", "Route Map"]
with st.sidebar:
    st.markdown("## 📦 SwiftRoute")
    st.caption("SMART COURIER MANAGEMENT")
    page = st.radio("WORKSPACE", pages)
    st.divider()
    st.caption("DAA Individual Capstone")
    st.caption("Manav Dutt Sharma | 2501730346")

st.markdown('<div class="hero"><div class="tag" style="color:#e6b99f">DELIVERY INTELLIGENCE / DAA PROJECT</div><h1>Smart Courier Delivery System</h1><p>Prioritize parcels, optimize vehicle capacity and plan efficient delivery routes.</p></div>', unsafe_allow_html=True)

if page == "Overview":
    st.markdown('<div class="tag">AT A GLANCE</div>', unsafe_allow_html=True)
    st.header("Operations overview")
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Total parcels",len(parcels))
    c2.metric("High priority",sum(p["priority"].title()=="High" for p in parcels))
    c3.metric("Combined weight",f'{sum(int(p["weight"]) for p in parcels)} kg')
    c4.metric("Parcel value",sum(int(p["value"]) for p in parcels))
    st.divider()
    left,right=st.columns(2)
    with left:
        st.subheader("Priority distribution")
        counts=df["priority"].str.title().value_counts().reindex(["High","Medium","Low"],fill_value=0)
        fig,ax=plt.subplots(figsize=(5,3.2))
        ax.pie(counts.values,labels=counts.index,autopct="%1.0f%%",startangle=90,
               colors=["#b65f43","#d9a66c","#8b9a75"],wedgeprops={"width":.42})
        fig.patch.set_facecolor("#fffdf9"); st.pyplot(fig,use_container_width=True); plt.close(fig)
    with right:
        st.subheader("Parcel weights")
        fig,ax=plt.subplots(figsize=(5,3.2))
        ax.bar(df["parcel_id"],df["weight"].astype(int),color="#b97854")
        ax.set_ylabel("Weight (kg)"); ax.spines[["top","right"]].set_visible(False)
        fig.patch.set_facecolor("#fffdf9"); st.pyplot(fig,use_container_width=True); plt.close(fig)
    st.subheader("Parcel register")
    st.dataframe(df,use_container_width=True,hide_index=True)

elif page == "Parcel Sorting":
    st.markdown('<div class="tag">ALGORITHM 01</div>',unsafe_allow_html=True)
    st.header("Parcel sorting")
    st.write("Merge Sort orders parcels by earliest deadline, then by priority.")
    if st.button("Run Merge Sort"):
        t=time.perf_counter(); result=merge_sort(parcels); ms=(time.perf_counter()-t)*1000
        st.success("Parcels sorted successfully.")
        st.dataframe(pd.DataFrame(result),use_container_width=True,hide_index=True)
        st.metric("Execution time",f"{ms:.4f} ms")
    st.caption("Time: O(n log n) | Auxiliary space: O(n)")

elif page == "Vehicle Load (Knapsack)":
    st.markdown('<div class="tag">ALGORITHM 02</div>',unsafe_allow_html=True)
    st.header("Vehicle load optimizer")
    st.write("0/1 Knapsack selects parcels with maximum total value without exceeding vehicle capacity.")
    capacity=st.number_input("Vehicle capacity (kg)",min_value=1,max_value=1000,value=10)
    if st.button("Optimize vehicle load"):
        selected,dp=knapsack(parcels,int(capacity))
        weight=sum(int(p["weight"]) for p in selected); value=sum(int(p["value"]) for p in selected)
        st.success("Best parcel combination calculated.")
        st.dataframe(pd.DataFrame(selected),use_container_width=True,hide_index=True)
        a,b,c=st.columns(3); a.metric("Selected parcels",len(selected)); b.metric("Used capacity",f"{weight}/{capacity} kg"); c.metric("Total value",value)
    st.caption("Time and space: O(nW), where W is vehicle capacity.")

elif page == "Shortest Paths":
    st.markdown('<div class="tag">ALGORITHM 03</div>',unsafe_allow_html=True)
    st.header("Shortest path finder")
    source=st.selectbox("Starting location",list(graph.keys()))
    if st.button("Calculate shortest paths"):
        distances,previous=dijkstra(graph,source); rows=[]
        for dest,distance in distances.items():
            path=get_path(previous,dest)
            rows.append({"Destination":dest,"Distance (km)":distance if distance!=float("inf") else "Unreachable","Route":" → ".join(path) if path else "No path"})
        st.success(f"Shortest paths from {source} calculated.")
        st.dataframe(pd.DataFrame(rows),use_container_width=True,hide_index=True)
    st.caption("Priority queue implementation: O((V + E) log V).")

elif page == "Route Planner":
    st.markdown('<div class="tag">ALGORITHM 04</div>',unsafe_allow_html=True)
    st.header("Multi-stop route planner")
    start_node=st.selectbox("Starting location",list(graph.keys()),index=list(graph).index("Warehouse") if "Warehouse" in graph else 0)
    if st.button("Build delivery route"):
        t=time.perf_counter(); route,distance,all_dist,all_paths=nearest_neighbor(graph,start_node); ms=(time.perf_counter()-t)*1000
        st.success("Delivery route generated.")
        st.subheader("Suggested sequence"); st.markdown(" ** → ** ".join(route))
        a,b=st.columns(2); a.metric("Total route distance",f"{distance:.1f} km"); b.metric("Calculation time",f"{ms:.4f} ms")
        rows=[]
        for i in range(len(route)-1):
            x,y=route[i],route[i+1]
            rows.append({"From":x,"To":y,"Distance (km)":all_dist[x][y],"Connecting path":" → ".join(all_paths[x][y])})
        st.subheader("Leg-by-leg details"); st.dataframe(pd.DataFrame(rows),use_container_width=True,hide_index=True)
        st.caption("Nearest Neighbor is a heuristic and does not guarantee the globally optimal TSP tour.")

elif page == "Route Map":
    st.markdown('<div class="tag">ROUTE VISUALIZATION</div>',unsafe_allow_html=True)
    st.header("Delivery network map")
    start_node=st.selectbox("Starting location",list(graph.keys()),index=list(graph).index("Warehouse") if "Warehouse" in graph else 0)
    if st.button("Generate route map"):
        route,distance,all_dist,all_paths=nearest_neighbor(graph,start_node)
        G=nx.Graph()
        for node,neighbors in graph.items():
            for neighbor,weight in neighbors: G.add_edge(node,neighbor,weight=weight)
        pos=nx.spring_layout(G,seed=17,k=1.0)
        highlighted=set()
        for i in range(len(route)-1):
            path=all_paths[route[i]][route[i+1]]
            for j in range(len(path)-1): highlighted.add(tuple(sorted((path[j],path[j+1]))))
        fig,ax=plt.subplots(figsize=(10,6)); fig.patch.set_facecolor("#fffdf9"); ax.set_facecolor("#fffdf9")
        nx.draw_networkx_edges(G,pos,ax=ax,edge_color="#b9ada2",width=2)
        nx.draw_networkx_edges(G,pos,ax=ax,edgelist=list(highlighted),edge_color="#b65336",width=4)
        nx.draw_networkx_nodes(G,pos,ax=ax,node_color="#d9a66c",node_size=1600,edgecolors="white",linewidths=2)
        nx.draw_networkx_labels(G,pos,ax=ax,font_size=10,font_weight="bold")
        nx.draw_networkx_edge_labels(G,pos,edge_labels=nx.get_edge_attributes(G,"weight"),ax=ax)
        ax.set_title(f"Suggested delivery tour | {distance:.1f} km",fontsize=15,fontweight="bold"); ax.axis("off")
        st.pyplot(fig,use_container_width=True); plt.close(fig)
        st.success("Route map generated."); st.write(" → ".join(route)); st.metric("Total route distance",f"{distance:.1f} km")

st.divider()
st.caption("SwiftRoute | Smart Courier Delivery & Route Optimization System | DAA Capstone")
