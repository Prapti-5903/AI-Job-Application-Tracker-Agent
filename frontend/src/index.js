// index.js
// ---------
// This is the very first file that runs. It "mounts" our whole React
// app (starting with <App />) into the <div id="root"> in index.html.

import React from "react";
import ReactDOM from "react-dom/client";

// Bootstrap's CSS - gives us ready-made styling for buttons, cards, forms, etc.
import "bootstrap/dist/css/bootstrap.min.css";

import App from "./App";

const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
