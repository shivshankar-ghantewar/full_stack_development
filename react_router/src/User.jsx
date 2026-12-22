import React from 'react'
import Nav from './Nav'
import { Link } from 'react-router-dom'


const User = () => {
    const users=[
        {id:1,name:"batman",email:'batman@gmail.com',age:20},
        {id:2,name:"ironman",email:'ironman@gmail.com',age:20},
        {id:3,name:"superman",email:'superman@gmail.com',age:20},
        {id:4,name:"spiderman",email:'spiderman@gmail.com',age:20},
    ]


  return (
    <div>
        <Nav/>
         {/* <Dynamic_navigation_bar/> */}
        <div>
            {users.map((data)=><div key={data.id}> 
                <Link to={`/user/${data.id}`}><h2>{data.name}</h2></Link>
            </div>)}
        </div>
    </div>
  )
}

export default User
