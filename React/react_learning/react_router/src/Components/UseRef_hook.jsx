import React, { useRef } from "react";

const UseRef_hook = () => {
  const bgref = useRef(null);

  const bgchange = () => {
    const colors = [
      "yellow",
      "pink",
      "blue",
      "orange",
      "purple",
      "red",
      "green",
      "black",
    ];
    bgref.current.style.backgroundColor =
      colors[Math.floor(Math.random() * colors.length)];
  };

  console.log("Re-rendered Components");

  return (
    <div
      ref={bgref}
      style={{
        height: "100vh",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
      }}
    >
      <button onClick={bgchange}>change background</button>
    </div>
  );
};

export default UseRef_hook;
