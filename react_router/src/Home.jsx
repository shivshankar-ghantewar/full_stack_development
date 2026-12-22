import React from 'react'
import Nav from './Nav'
import { useNavigate } from 'react-router-dom'
import Dynamic_navigation_bar from './Dynamic_navigation_bar';


const Home = () => {
  const Navigate=useNavigate();
  return (
    <div>
        <Nav/>
        {/* <Dynamic_navigation_bar/> */}
      <p>this is home page</p>
      <button onClick={()=>Navigate('/user')}>user click</button>
      <button onClick={()=>Navigate('/contact')}>contact click</button>
    </div>
  )
}

export default Home
