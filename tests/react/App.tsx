// Test harness: renders every React component from assets/motion/react so tests can drive them.
import { useRef, useState } from "react";
import { createRoot } from "react-dom/client";
import { AnimatedList, BottomSheet, Dropdown, Modal, PrimaryButton, Tabs, ToastStack } from "../../assets/motion/react/examples";
import { ArrowRightIcon, BellIcon, CheckIcon, type AnimatedIconHandle } from "../../assets/motion/react/AnimatedIcon";

function App() {
  const [modal, setModal] = useState(false);
  const [sheet, setSheet] = useState(false);
  const [toasts, setToasts] = useState<{ id: number; text: string }[]>([]);
  const [items, setItems] = useState(["a", "b", "c", "d"].map((id) => ({ id, title: "รายการ " + id })));
  const [clicks, setClicks] = useState(0);
  const bell = useRef<AnimatedIconHandle>(null);
  const check = useRef<AnimatedIconHandle>(null);
  return (
    <main style={{ padding: 24, fontFamily: "system-ui" }}>
      <section id="btn"><PrimaryButton onClick={() => new Promise((r) => setTimeout(() => { setClicks((c) => c + 1); r(); }, 600))}>ดำเนินการต่อ</PrimaryButton><output id="clicks">{clicks}</output></section>
      <section id="tabs"><Tabs tabs={[{ id: "a", label: "ภาพรวม", content: <p id="pa">A</p> }, { id: "b", label: "รายงาน", content: <p id="pb">B</p> }]} /></section>
      <section id="dd"><Dropdown label="ตัวเลือก" items={["แก้ไข", "ลบ"]} /></section>
      <section><button id="openModal" onClick={() => setModal(true)}>modal</button><Modal open={modal} onClose={() => setModal(false)}><p id="modalBody">ยืนยัน</p><button id="closeModal" onClick={() => setModal(false)}>ปิด</button></Modal></section>
      <section><button id="openSheet" onClick={() => setSheet(true)}>sheet</button><BottomSheet open={sheet} onClose={() => setSheet(false)}><p id="sheetBody" style={{ height: 200 }}>ตัวกรอง</p></BottomSheet></section>
      <section><button id="addToast" onClick={() => setToasts((t) => [...t, { id: Date.now(), text: "บันทึกแล้ว " + (t.length + 1) }])}>toast</button>
        <button id="dismissToast" onClick={() => setToasts((t) => t.slice(1))}>dismiss</button>
        <ToastStack toasts={toasts} dismiss={(id) => setToasts((t) => t.filter((x) => x.id !== id))} /></section>
      <section id="list"><AnimatedList items={items} onRemove={(id) => setItems((x) => x.filter((i) => i.id !== id))} /></section>
      <section id="icons">
        <button id="bellBtn" onPointerEnter={() => bell.current?.start()} onPointerLeave={() => bell.current?.stop()}><BellIcon ref={bell} /></button>
        <ArrowRightIcon />
        <button id="checkBtn" onClick={() => check.current?.start()}><CheckIcon ref={check} /></button>
      </section>
    </main>
  );
}
createRoot(document.getElementById("root")!).render(<App />);
