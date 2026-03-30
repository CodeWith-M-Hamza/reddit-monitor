const BASE_URL = "/api";
export const getAllPosts = async () => {
  const res = await fetch(`${BASE_URL}/posts/all`);
  return res.json();
};

export const getRelevantPosts = async () => {
  const res = await fetch(`${BASE_URL}/posts/relevant`);
  return res.json();
};

export const runPipeline = async () => {
  const res = await fetch(`${BASE_URL}/pipeline/run`, {
    method: "POST",
  });
  return res.json();
};

export const sendNotification = async () => {
  const res = await fetch(`${BASE_URL}/notify`);
  return res.json();
};