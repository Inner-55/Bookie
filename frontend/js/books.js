document.addEventListener("DOMContentLoaded", () => {
  const list = document.getElementById("book-list");
  const message = document.getElementById("books-message");
  const count = document.getElementById("book-count");
  const search = document.getElementById("book-search");
  const modal = document.getElementById("book-modal");
  const modalContent = document.getElementById("book-modal-content");
  let books = [];

  document.getElementById("logout-button").addEventListener("click", () => {
    sessionStorage.removeItem("bookie_token");
    sessionStorage.removeItem("bookie_member_id");
    window.location.href = "index.html";
  });
  document.querySelector("[data-close-modal]").addEventListener("click", closeModal);
  modal.addEventListener("click", e => { if (e.target === modal) closeModal(); });
  document.addEventListener("keydown", e => { if (e.key === "Escape") closeModal(); });
  function closeModal(){ modal.hidden = true; }

  function palette(book) {
    const colors = ["cover-olive","cover-rust","cover-blue","cover-plum","cover-sand","cover-green"];
    const seed = Array.from(String(book.book_name || "book")).reduce((a,c)=>a+c.charCodeAt(0),0);
    return colors[seed % colors.length];
  }
  function makeCover(book, extra="") {
    const cover = document.createElement("span");
    cover.className = `book-cover ${palette(book)} ${extra}`;
    const inner = document.createElement("span"); inner.className = "cover-inner";
    [["cover-label","BOOKIE LIBRARY"],["cover-title",book.book_name],["cover-author",book.book_author]].forEach(([cls,text])=>{
      const s=document.createElement("span"); s.className=cls; s.textContent=text || ""; inner.append(s);
    });
    cover.append(inner); return cover;
  }
  function openBook(book) {
    modalContent.replaceChildren();
    const layout=document.createElement("div"); layout.className="detail-layout";
    layout.append(makeCover(book,"detail-cover"));
    const copy=document.createElement("div"); copy.className="detail-copy";
    const category=document.createElement("p"); category.className="eyebrow"; category.textContent=book.book_category || "BOOKIE COLLECTION";
    const title=document.createElement("h2"); title.id="modal-title"; title.textContent=book.book_name;
    const author=document.createElement("p"); author.className="detail-author"; author.textContent=`by ${book.book_author || "Unknown author"}`;
    const status=document.createElement("p"); status.className=Number(book.is_rented)===1?"status status-rented":"status status-available";
    status.textContent=Number(book.is_rented)===1?"Currently on loan":"Available to borrow";
    const note=document.createElement("p"); note.className="muted"; note.textContent="Ready for a new chapter? Borrow this book and it will appear on your member card.";
    const rent=document.createElement("button"); rent.type="button"; rent.className="primary rent-button";
    rent.textContent=Number(book.is_rented)===1?"Currently on loan":"Rent this book";
    rent.disabled=Number(book.is_rented)===1;
    rent.addEventListener("click",async()=>{
      rent.disabled=true; rent.textContent="Processing…";
      try {
        await window.apiRequest(`/books/${encodeURIComponent(book.book_id)}/rent`,{method:"POST"});
        book.is_rented=1;
        closeModal(); renderBooks();
      } catch(err) {
        rent.disabled=false; rent.textContent="Rent this book";
        const error=document.createElement("p"); error.className="message"; error.textContent=err.message; copy.append(error);
      }
    });
    copy.append(category,title,author,status,note,rent); layout.append(copy); modalContent.append(layout); modal.hidden=false;
  }
  function renderBooks(){
    const q=search.value.trim().toLowerCase();
    const filtered=books.filter(b=>[b.book_name,b.book_author,b.book_category].some(v=>String(v||"").toLowerCase().includes(q)));
    list.replaceChildren();
    filtered.forEach(book=>{
      const card=document.createElement("button"); card.type="button"; card.className="book-card"; card.setAttribute("aria-label",`View ${book.book_name}`);
      card.append(makeCover(book));
      const info=document.createElement("span"); info.className="book-info";
      const title=document.createElement("strong"); title.textContent=book.book_name || "Untitled";
      const author=document.createElement("span"); author.textContent=book.book_author || "Author unavailable";
      const meta=document.createElement("span"); meta.className="book-meta";
      const category=document.createElement("span"); category.textContent=book.book_category || "Uncategorised";
      const status=document.createElement("span"); status.className=Number(book.is_rented)===1?"status status-rented":"status status-available";
      status.textContent=Number(book.is_rented)===1?"On loan":"Available";
      meta.append(category,status); info.append(title,author,meta); card.append(info);
      card.addEventListener("click",()=>openBook(book)); list.append(card);
    });
    count.textContent=`${filtered.length} ${filtered.length===1?"book":"books"} in the collection`;
    if(!filtered.length){const empty=document.createElement("p");empty.className="empty-state";empty.textContent=q?"No books match that search.":"The collection is waiting for its first book.";list.append(empty);}
  }
  async function loadBooks(){
    message.textContent=""; count.textContent="Loading collection…";
    try {
      const data=await window.apiRequest(window.API_ROUTES.books);
      books=(Array.isArray(data)?data:(data.books||[])).map(b=>Array.isArray(b)?({book_id:b[0],book_name:b[1],book_author:b[2],book_category:b[3],is_rented:b[4]}):b);
      renderBooks();
    } catch(err) {
      count.textContent="Collection unavailable";
      message.textContent=err.message;
    }
  }
  search.addEventListener("input",renderBooks);
  loadBooks();
});
