function Modal({isOpen, title, children, onClose, onConfirm}){
    if (!isOpen) return null;

    return (
        <div className="modal-backdrop">
            <div className="modal">
                <h2>{title}</h2>

                {children}

                <button onClick={onClose}>Cancel</button>

                <button onClick={onConfirm}>Confirm</button>

            </div>
        </div>
    )
}

export default Modal;
