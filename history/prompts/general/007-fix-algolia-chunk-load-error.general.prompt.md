---
id: "007"
title: "Fix Algolia Search Chunk Load Error"
stage: "general"
date: "2026-05-03"
surface: "agent"
model: "Gemini 3 Flash"
feature: "none"
branch: "main"
user: "USER"
command: "npm run clear"
labels: ["debugging", "docusaurus", "webpack", "cache"]
links:
  spec: "null"
  ticket: "null"
  adr: "null"
  pr: "null"
files:
 - ".docusaurus"
 - "node_modules/.cache"
tests:
 - "N/A"
---

# Prompt History Record

## Prompt Text
```
Uncaught runtime errors:
×
ERROR
Loading chunk vendors-node_modules_docsearch_react_dist_esm_DocSearchModal_js failed.
(error: http://localhost:3000/vendors-node_modules_docsearch_react_dist_esm_DocSearchModal_js.js)
ChunkLoadError
    at __webpack_require__.f.j (http://localhost:3000/runtime~main.js:804:29)
    at http://localhost:3000/runtime~main.js:146:40
    at Array.reduce (<anonymous>)
    at __webpack_require__.e (http://localhost:3000/runtime~main.js:145:67)
    at fn.e (http://localhost:3000/runtime~main.js:341:50)
    at importDocSearchModalIfNeeded (webpack-internal:///./node_modules/@docusaurus/theme-search-algolia/lib/theme/SearchBar/index.js:28:153)
    at executeDispatch (webpack-internal:///./node_modules/react-dom/cjs/react-dom-client.development.js:19115:9)
    at runWithFiberInDEV (webpack-internal:///./node_modules/react-dom/cjs/react-dom-client.development.js:871:30)
    at processDispatchQueue (webpack-internal:///./node_modules/react-dom/cjs/react-dom-client.development.js:19165:19)
    at eval (webpack-internal:///./node_modules/react-dom/cjs/react-dom-client.development.js:19766:9)
...
```

## Response Text
Identified the issue as a `ChunkLoadError` common in Docusaurus development when Webpack chunks are recompiled but the browser retains a stale state. Ran `npm run clear` to wipe the `.docusaurus` and `node_modules/.cache` directories. Instructed the user to restart the development server and perform a hard refresh (`Ctrl+Shift+R`) in the browser to resolve the hash mismatch.
