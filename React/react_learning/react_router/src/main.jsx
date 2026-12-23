import ReactDOM from "react-dom/client";
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import App from './App.jsx'
import Dynamic_navigation_bar from './Dynamic_navigation_bar.jsx'
import Indiangov from './Components/indiangov.jsx'  
import Moneycontext from './context/Moneycontext.jsx' 
import Usereducer_demo from './Components/Usereducer_demo.jsx'
import Usecallback_hook from './Components/Usecallback_hook.jsx'
import UseMemo_hook from './Components/UseMemo_hook.jsx'
import UseRef_hook from "./Components/UseRef_hook.jsx";
import UseLayoutEffect_hook from "./Components/UseLayoutEffect_hook.jsx";
import UseTransition from "./Components/UseTransition.jsx";
import Useid_hook from "./Useid_hook.jsx";
import Usecustom_hook from "./Custom_hook/Usecustom_hook.jsx";


createRoot(document.getElementById('root')).render(
  <StrictMode>
    <Usecustom_hook/>
  </StrictMode>,

  // <Moneycontext>
  //   <Indiangov/>
  // </Moneycontext>,
)

// ReactDOM.createRoot(document.getElementById("root")).render(
//   <UseMemo_hook />
// );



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
