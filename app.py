import streamlit as st
import networkx as nx
import random
import matplotlib.pyplot as plt

# ---------------- TITLE ----------------
st.title("📊 Network Adoption Simulation")

st.markdown("""
This simulation shows how an idea/product spreads in a network.
Users adopt based on influence from their neighbors.
""")

# ---------------- SIDEBAR ----------------
st.sidebar.header("Controls")

num_nodes = st.sidebar.slider("Number of Users", 10, 100, 30)
prob = st.sidebar.slider("Connection Probability", 0.05, 0.5, 0.1)
threshold = st.sidebar.slider("Adoption Threshold (%)", 10, 100, 30)
steps = st.sidebar.slider("Simulation Steps", 1, 15, 5)

# ---------------- GENERATE GRAPH ----------------
if st.sidebar.button("Generate Network"):
    G = nx.erdos_renyi_graph(num_nodes, prob)
    st.session_state["graph"] = G

# ---------------- LOAD GRAPH ----------------
if "graph" in st.session_state:
    G = st.session_state["graph"]

    # ---------------- SEED USERS ----------------
    degree_dict = dict(G.degree())
    seed_users = sorted(degree_dict, key=degree_dict.get, reverse=True)[:3]

    st.write("### Seed Users (Initial Adopters):", seed_users)

    # ---------------- SIMULATION ----------------
    adopted = set(seed_users)
    adoption_count = []

    for step in range(steps):
        new_adopted = set(adopted)

        for node in G.nodes():
            if node not in adopted:
                neighbors = list(G.neighbors(node))
                if len(neighbors) > 0:
                    adopted_neighbors = [n for n in neighbors if n in adopted]

                    if len(adopted_neighbors) / len(neighbors) > (threshold / 100):
                        new_adopted.add(node)

        adopted = new_adopted
        adoption_count.append(len(adopted))

    # ---------------- OUTPUT ----------------
    st.write("### Adoption Over Time:", adoption_count)
    st.write("### Total Adopted Users:", len(adopted))

    # ---------------- CLEAN GRAPH ----------------
    st.subheader("Network Visualization")

    pos = nx.spring_layout(G, seed=42)  # stable layout

    fig1, ax1 = plt.subplots(figsize=(7, 5))
    fig1.patch.set_facecolor('white')  # white background
    ax1.set_facecolor('white')

    # Node colors
    node_colors = ["green" if node in adopted else "lightgray" for node in G.nodes()]

    nx.draw_networkx(
        G,
        pos,
        node_color=node_colors,
        node_size=500,
        edge_color="gray",
        font_size=8,
        font_color="black",
        ax=ax1
    )

    ax1.set_title("Network Graph (Adoption Spread)", color="black")
    ax1.axis("off")

    st.pyplot(fig1)

    # ---------------- LINE GRAPH ----------------
    st.subheader("Adoption Growth Over Time")

    fig2, ax2 = plt.subplots(figsize=(7, 4))
    fig2.patch.set_facecolor('white')
    ax2.set_facecolor('white')

    ax2.plot(adoption_count, marker='o')
    ax2.set_xlabel("Steps")
    ax2.set_ylabel("Adopted Users")
    ax2.set_title("Adoption Growth")

    st.pyplot(fig2)

# ---------------- RESET ----------------
if st.sidebar.button("Reset"):
    st.session_state.clear()
