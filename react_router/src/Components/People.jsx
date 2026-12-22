import React, { useContext } from 'react'
import Mycontext from '../context/Mycontext'

const People = () => {
  const {name,salary,role,counter,setcounter}=useContext(Mycontext);  // destructuring 
 
  return (
    <div>
      <h1>this is people component </h1>
      <h1>Name={name}</h1>
      <h1>Salary={salary}</h1>
      <h1>Role={role}</h1>
      <h1>counter={counter}</h1>
      <button onClick={()=>setcounter(counter + 1)}>Increase</button>
      <button onClick={()=>setcounter(counter - 1)}>Decrease</button>
    </div>
  )
}

export default People
