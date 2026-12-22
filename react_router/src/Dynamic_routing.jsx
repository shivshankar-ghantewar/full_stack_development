import React from 'react'
import Nav from './Nav'
import { Navigate, useLocation, useParams } from 'react-router-dom'


const Dynamic_routing = () => {
     const users=[
        {id:1,name:"batman",email:'batman@gmail.com',age:20},
        {id:2,name:"ironman",email:'ironman@gmail.com',age:20},
        {id:3,name:"superman",email:'superman@gmail.com',age:20},
        {id:4,name:"spiderman",email:'spiderman@gmail.com',age:20},
    ]
    console.log(useParams());  // use to get id from url
    const {slug}=useParams();
    console.log(useLocation());  // get the exact path of url  
    const uselocation=useLocation(); 
    const specific_user=users.find(data=>data.id==slug);
  return (
    <div>
          <Nav/>
           <h1>id={specific_user.id}</h1>
           <h1>name={specific_user.name}</h1>
           <h1>gmail={specific_user.email}</h1>
           <h1>age={specific_user.age}</h1>
           <div>
            {uselocation.pathname=="/user/3"  && <div><h1>hello={specific_user.name}</h1></div>}
           </div>

          
           
    </div>
  )
}

export default Dynamic_routing
