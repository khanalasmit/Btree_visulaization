# B-tree Visualization App

This project provides an interactive B-tree visualization web app using Streamlit and Graphviz. Users can insert and delete items, set the B-tree order, and view the current tree structure as an image.

## Features
- **Set B-tree order**: Choose the maximum number of children per node (order) from the sidebar.
- **Insert items**: Add integer keys to the B-tree using the sidebar input and button.
- **Delete items**: Remove integer keys from the B-tree using the sidebar input and button.
- **Visualize structure**: The app displays the current B-tree as a PNG image in the center of the page after each operation.

## Files
- `Btree.py`: Contains the B-tree and node implementation, including insertion, deletion, and Graphviz rendering.
- `app.py`: Streamlit app for user interaction and visualization.

## Requirements
- Python 3.8+
- [Streamlit](https://streamlit.io/) (`pip install streamlit`)
- [graphviz](https://graphviz.gitlab.io/download/), and Python package (`pip install graphviz`)
- [Pillow](https://pillow.readthedocs.io/) (`pip install pillow`)

## How to Run
1. Install dependencies:
   ```bash
   pip install streamlit graphviz pillow
   ```
   Also install Graphviz system package (see [Graphviz install guide](https://graphviz.gitlab.io/download/)).

2. Start the app:
   ```bash
   streamlit run app.py
   ```

3. Use the sidebar to set the B-tree order, insert, and delete items. The tree image updates automatically.

## Usage Notes
- The B-tree order is the maximum number of children per node (minimum 3, maximum 10).
- Only integer keys are supported for insertion and deletion.
- The visualization is generated using Graphviz and displayed as a PNG image.
- The app clears the tree and reinitializes if the order is changed.

## Example
- Insert values like `10`, `20`, `5`, etc. and see the tree update.
- Delete values to see the tree restructure.

## Troubleshooting
- If the image does not display, ensure Graphviz is installed and available in your system PATH.
- If you change the order, the tree will reset and all previous keys will be lost.

## License
MIT License
