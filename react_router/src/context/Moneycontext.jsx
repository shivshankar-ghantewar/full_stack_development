import React, { useState } from 'react'
import Mycontext from './Mycontext'

const Moneycontext = (props) => {
    const [counter,setcounter]=useState(1);
    const name="shiv";
    const salary=70000;
    const role="fullstack developer";
  return (
    <div>
      <Mycontext.Provider value={{name,salary,role,counter,setcounter}}>
            {props.children}
      </Mycontext.Provider>
    </div>
  )
}

export default Moneycontext;
