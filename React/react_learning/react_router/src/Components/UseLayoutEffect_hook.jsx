import React, { useLayoutEffect, useState } from 'react'

const UseLayoutEffect_hook = () => {

const [color, setcolor]=useState("yellow");

const mystyle={margin:'5px', textAlign:'center', color:'blue'}

 useLayoutEffect (()=>{
document.body.style.backgroundColor=color;
},[color]);


  return (
    <div>
        <div style={{textAlign:"center", padding:"20px"}}>
            <h2>current color= {color}</h2>
            <button onClick={()=>{setcolor("red")}} style={mystyle}>red</button>
            <button onClick={()=>{setcolor("blue")}} style={mystyle}>blue</button>
            <button onClick={()=>{setcolor("pink")}} style={mystyle}>pink</button>
            <button onClick={()=>{setcolor("green")}} style={mystyle}>green</button>
        </div>
    </div>
  )
}

export default UseLayoutEffect_hook
