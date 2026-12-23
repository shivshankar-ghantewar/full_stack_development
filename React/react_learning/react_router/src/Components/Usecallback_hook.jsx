import React, { useCallback, useState } from 'react'

const Usecallback_hook = () => {
    const [count, setcount]=useState(0);


    // stores the function once and render when call
    const greet=useCallback(()=>{
        console.log("Hello!");
    },[])


  return (
    <div>
      <h1>count={count}</h1>
      <button onClick={()=>setcount(count + 1)}>increase</button>
      <button onClick={greet}>Greet</button>        
    </div>
  )
}

export default Usecallback_hook
