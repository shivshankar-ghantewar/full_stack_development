import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App.jsx'
import Dynamic_navigation_bar from './Dynamic_navigation_bar.jsx'
import Indiangov from './Components/indiangov.jsx'  
import Moneycontext from './context/Moneycontext.jsx' 


createRoot(document.getElementById('root')).render(
  // <StrictMode>
  //   <Indiangov/>
  // </StrictMode>,
  <Moneycontext>
    <Indiangov/>
  </Moneycontext>,
)



// import React from "react";
// import ReactDOM from "react-dom/client";
// import {
//   createBrowserRouter,
//   RouterProvider
// } from "react-router";

// import Users from "./Users";

// const router = createBrowserRouter([
//   {
//     path: "/",
//     element: <Users />,
//     loader: async () => {
//       const response = await fetch(
//         "https://jsonplaceholder.typicode.com/users"
//       );

//       return response.json();
//     }
//   }
// ]);

// ReactDOM.createRoot(
//   document.getElementById("root")
// ).render(
//   <RouterProvider router={router} />
// );
